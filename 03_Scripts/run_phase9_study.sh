#!/bin/bash
set -e

# --- Get Script's Directory ---
# This allows the script to be run from anywhere.
SCRIPT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" &> /dev/null && pwd)
cd "$SCRIPT_DIR/.." # Change working directory to the project root
PYTHON_EXEC="../venv/bin/python"

# --- Configuration ---
# Default values, can be overridden by command-line arguments.
MODELS_TO_TEST=("llama3:8b" "gemma3:12b")
NUM_RUNS=5 # Start with a small number of runs for pilot, can be increased later
NUM_CYCLES=10

# Base directory for storing all raw data.
DATA_ROOT="04_RawData"

# --- Argument Parsing ---
# This loop parses flags like --num-runs and --num-cycles.
# All remaining arguments will be treated as model names.
MODEL_ARGS=()
while [[ "$#" -gt 0 ]]; do
    case $1 in
        --num-runs)
            NUM_RUNS="$2"
            shift # past argument
            shift # past value
            ;;
        --num-cycles)
            NUM_CYCLES="$2"
            shift # past argument
            shift # past value
            ;;
        *)
            # It's not a flag, so it must be a model name
            MODEL_ARGS+=("$1")
            shift # past argument
            ;;    esac
done

# If any model names were passed as arguments, they override the default list.
if [ ${#MODEL_ARGS[@]} -gt 0 ]; then
    MODELS_TO_TEST=("${MODEL_ARGS[@]}")
fi

# --- Main Execution Logic ---
echo "Starting Phase 9: Programmatic Normalization Strategy Study..."
echo "Models: ${MODELS_TO_TEST[@]}"
echo "Runs per model: $NUM_RUNS"
echo "Cycles per run: $NUM_CYCLES"

# Create a unique timestamp for this entire run
STUDY_TIMESTAMP=$(date +"%Y%m%d_%H%M%S")

for model in "${MODELS_TO_TEST[@]}"; do
    # Replace colon with a dash for safe directory names, e.g., "gemma3:4b" -> "gemma3-4b"
    model_safename=$(echo "$model" | tr ':' '-')

    echo "----------------------------------------------------"
    echo "Testing MODEL: $model, [Phase 9]"
    echo "----------------------------------------------------"

    for (( run=1; run<=$NUM_RUNS; run++ )); do
        
        run_id="phase9_${STUDY_TIMESTAMP}_model_${model_safename}_run_${run}"
        run_dir="${DATA_ROOT}/Phase09/${run_id}"
        mkdir -p "$run_dir"

        echo "  Starting Run #$run for [${model} / Phase 9] | ID: $run_id"

        # Initial input for the first cycle
        current_input_file="01_TestDefinitions/alternating_subsequence_processor/initial_code.py"
        
        # Run the 10 cycles
        # The `last_output` variable will hold the full stdout of the python script
        last_output=""
        for (( cycle=1; cycle<=$NUM_CYCLES; cycle++ )); do
            
            cycle_output_dir="${run_dir}/cycle_${cycle}"
            
            echo "    (Cycle $cycle) Calling Phase 9 worker script..."
            
            # Execute the worker script and capture its full output
            last_output=$($PYTHON_EXEC 03_Scripts/run_phase9_cycle.py \
                --model "$model" \
                --cycle-num "$cycle" \
                --python-exec "$PYTHON_EXEC" \
                --run-id "$run_id" \
                --input-file "$current_input_file" \
                --output-dir "$cycle_output_dir")
            
            # Parse the status and next input file from the script's output
            cycle_status=$(echo "$last_output" | grep "__STATUS__" | sed 's/__STATUS__//' | xargs)
            next_input=$(echo "$last_output" | grep "__NEXT_INPUT__" | sed 's/__NEXT_INPUT__//' | xargs)

            echo "    (Cycle $cycle) Worker finished with status: ${cycle_status}"

            if [ "$cycle_status" == "CYCLE_SUCCESS" ]; then
                # The cycle succeeded, update the input file for the next iteration
                current_input_file=$next_input
            else
                # The cycle failed or errored, stop this run
                echo "    (Cycle $cycle) Run failed. Halting this run."
                break
            fi

        done # End of cycles loop

        echo "  Run #$run finished. Results in: $run_dir"
        echo ""

    done # End of runs loop
done # End of models loop

echo "----------------------------------------------------"
echo "Phase 9 Study Finished."
echo "----------------------------------------------------"
