import json
import re
from pathlib import Path
import pandas as pd

def parse_phase1_to_3_run(run_dir):
    """Parses a run directory for Phases 1-3 to determine the final outcome."""
    run_name = run_dir.name
    
    # Extract details from the run directory name
    match = re.search(r"model_([a-zA-Z0-9_-]+)_phase_(\d+)_run_(\d+)", run_name)
    if not match:
        return None

    model = match.group(1).replace('-', ':')
    phase = f"Phase{int(match.group(2)):02d}"
    run_num = int(match.group(3))
    
    # Find the last cycle that was attempted
    cycle_dirs = sorted([d for d in run_dir.glob("cycle_*") if d.is_dir()], key=lambda x: int(x.name.split('_')[1]), reverse=True)
    
    if not cycle_dirs:
        return {
            "phase": phase, "model": model, "run_num": run_num, "task": "alternating_subsequence_processor",
            "outcome": "NO_CYCLES_FOUND", "details": ""
        }
        
    last_cycle_dir = cycle_dirs[0]
    last_cycle_num = int(last_cycle_dir.name.split('_')[1])
    result_file = last_cycle_dir / f"cycle_{last_cycle_num}_result.json"

    if not result_file.exists():
        return {
            "phase": phase, "model": model, "run_num": run_num, "task": "alternating_subsequence_processor",
            "outcome": "MISSING_JSON", "details": f"Failed at Cycle {last_cycle_num}"
        }

    try:
        with open(result_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        status = data.get("status", "UNKNOWN_STATUS")
        # For these phases, CYCLE_SUCCESS on the final run means overall success.
        # Any other status means the run was halted and thus failed.
        # We need to know if it completed all cycles successfully.
        max_cycles_in_run = 10 # As defined in run_pilot_study.sh
        if status == "CYCLE_SUCCESS" and last_cycle_num == max_cycles_in_run:
             outcome = "SUCCESS"
        else:
             outcome = "FAILURE"
             
        return {
            "phase": phase, "model": model, "run_num": run_num, "task": "alternating_subsequence_processor",
            "outcome": outcome, "details": f"Stopped at Cycle {last_cycle_num} with status {status}"
        }

    except (json.JSONDecodeError, KeyError) as e:
        return {
            "phase": phase, "model": model, "run_num": run_num, "task": "alternating_subsequence_processor",
            "outcome": "JSON_ERROR", "details": f"Error parsing {result_file.name}: {e}"
        }


def parse_phase11_run(run_dir):
    """Parses a Phase 11 run directory by reading its master log file."""
    log_file = run_dir / "phase11_run.log"
    if not log_file.exists():
        return []

    model = "Unknown"
    results = []
    
    with open(log_file, 'r', encoding='utf-8') as f:
        for line in f:
            if "Model:" in line:
                model_match = re.search(r"Model: (.*)", line)
                if model_match:
                    model = model_match.group(1).strip()
            
            if "Summary:" in line:
                summary_match = re.search(r"Summary: (\d+)/(\d+) tasks passed.", line)
                if summary_match:
                    succeeded = int(summary_match.group(1))
                    total = int(summary_match.group(2))
                    outcome = "SUCCESS" if succeeded == total else ("FAILURE" if succeeded == 0 else "PARTIAL")
                    results.append({
                        "phase": "Phase11", "model": model, "run_num": run_dir.name, "task": "ALL",
                        "outcome": outcome, "details": f"{succeeded}/{total} tasks passed"
                    })
    return results

def main():
    """Finds all log files, aggregates the data, and prints a summary."""
    base_data_dir = Path("04_RawData")
    all_results = []
    
    print(f"Scanning for results in {base_data_dir}...")

    # --- Process Phases 1-3 ---
    for phase_dir in base_data_dir.glob("Phase0*"):
        if not phase_dir.is_dir():
            continue
        for run_dir in phase_dir.iterdir():
            if not run_dir.is_dir():
                continue
            result = parse_phase1_to_3_run(run_dir)
            if result:
                all_results.append(result)

    # --- Process Phase 11 ---
    for run_dir in base_data_dir.glob("phase11_run_*"):
        if not run_dir.is_dir():
            continue
        all_results.extend(parse_phase11_run(run_dir))

    if not all_results:
        print("No results found.")
        return
        
    # --- Display Results using Pandas ---
    df = pd.DataFrame(all_results)
    
    print("\n--- Raw Results Data ---")
    print(df.to_markdown(index=False))
    
    # --- Create Summary Table ---
    # For Ph1-3, we count SUCCESS/FAILURE runs for the single task
    # For Ph11, we count SUCCESS/PARTIAL/FAILURE for the whole run
    
    summary = df.groupby(['phase', 'model', 'outcome']).size().unstack(fill_value=0)
    
    print("\n\n--- Aggregated Summary ---")
    print(summary.to_markdown())
    
    # --- Detailed Phase 11 Summary ---
    df_ph11 = df[df['phase'] == 'Phase11']
    if not df_ph11.empty:
        print("\n\n--- Phase 11 Detailed Summary ---")
        print(df_ph11[['model', 'run_num', 'outcome', 'details']].to_markdown(index=False))


if __name__ == "__main__":
    main()
