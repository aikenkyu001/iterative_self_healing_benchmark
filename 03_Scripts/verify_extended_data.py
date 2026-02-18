import json
import re
from pathlib import Path
import pandas as pd
import sys

def parse_run_directory(run_dir):
    """Generic parser for a run directory to determine the final outcome."""
    run_name = run_dir.name
    
    # Attempt to extract details from the run directory name
    # Format: {phase_name}_{timestamp}_model_{model_name}_run_{run_num}
    # Or: pilot_{timestamp}_model_{model_name}_phase_{phase_num}_run_{run_num}
    match = re.search(r"(phase\d+|pilot)_.+model_([a-zA-Z0-9:.-]+)_(?:phase_(\d+)_)?run_(\d+)", run_name)
    if not match:
        return None

    phase_marker, model, phase_num_alt, run_num = match.groups()
    
    # Determine phase
    if phase_num_alt:
        phase = f"Phase{int(phase_num_alt):02d}"
    else:
        # Extract from parent directory name if not in run_name
        phase_match = re.search(r"Phase(\d+)", run_dir.parent.name)
        if phase_match:
            phase = f"Phase{int(phase_match.group(1)):02d}"
        else:
            phase = "Unknown"

    # Find the last cycle that was attempted
    cycle_dirs = sorted([d for d in run_dir.glob("cycle_*") if d.is_dir()], key=lambda x: int(x.name.split('_')[1]), reverse=True)
    
    if not cycle_dirs:
        return {
            "phase": phase, "model": model, "run_num": run_num,
            "outcome": "NO_CYCLES_FOUND", "details": ""
        }
        
    last_cycle_dir = cycle_dirs[0]
    last_cycle_num = int(last_cycle_dir.name.split('_')[1])
    result_file = last_cycle_dir / f"cycle_{last_cycle_num}_result.json"

    if not result_file.exists():
        return {
            "phase": phase, "model": model, "run_num": run_num,
            "outcome": "MISSING_JSON", "details": f"Failed at Cycle {last_cycle_num}"
        }

    try:
        with open(result_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        status = data.get("status", "UNKNOWN_STATUS")
        
        # In this experiment, any run that doesn't complete 10 cycles is a failure.
        max_cycles_in_run = 10 
        if status == "CYCLE_SUCCESS" and last_cycle_num >= max_cycles_in_run:
             outcome = "SUCCESS"
        else:
             outcome = "FAILURE"
             
        return {
            "phase": phase, "model": model, "run_num": run_num,
            "outcome": outcome, "final_cycle": last_cycle_num, "final_status": status
        }

    except (json.JSONDecodeError, KeyError) as e:
        return {
            "phase": phase, "model": model, "run_num": run_num,
            "outcome": "JSON_ERROR", "details": f"Error parsing {result_file.name}: {e}"
        }

def main(target_dir):
    """Finds all log files in a specific directory, aggregates data, and prints a summary."""
    base_data_dir = Path(target_dir)
    all_results = []
    
    if not base_data_dir.is_dir():
        print(f"Error: Directory not found: {target_dir}")
        return

    print(f"Scanning for results in {base_data_dir}...")

    for run_dir in base_data_dir.iterdir():
        if not run_dir.is_dir():
            continue
        result = parse_run_directory(run_dir)
        if result:
            all_results.append(result)

    if not all_results:
        print("No valid run directories found.")
        return
        
    df = pd.DataFrame(all_results).sort_values(by=["model", "run_num"])
    
    print("\n--- Raw Results Data ---")
    print(df.to_markdown(index=False))
    
    summary = df.groupby(['phase', 'model', 'outcome']).size().unstack(fill_value=0)
    
    print("\n\n--- Aggregated Summary ---")
    print(summary.to_markdown())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python verify_extended_data.py <path_to_phase_dir>")
    else:
        main(sys.argv[1])
