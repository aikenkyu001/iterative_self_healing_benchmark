import json
import pathlib
import pandas as pd
import re
from collections import defaultdict

def parse_run_id(run_id):
    """Parses model, phase, and run number from the run_id string."""
    match = re.search(r'model_(.+)_phase_(\d+)_run_(\d+)', run_id)
    if match:
        model = match.group(1).replace('-', ':') # Revert safe name back to original
        phase = int(match.group(2))
        run_num = int(match.group(3))
        return model, phase, run_num
    return None, None, None

def analyze_run(run_dir):
    """Analyzes all cycle JSON files in a single run directory."""
    def get_cycle_num_from_path(path):
        match = re.search(r"cycle_(\d+)_", path.name)
        return int(match.group(1)) if match else -1
        
    cycle_files = sorted(run_dir.glob("**/cycle_*_result.json"), key=get_cycle_num_from_path)

    survival_cycles = 0
    healing_attempted = False
    healing_successful = False
    
    if not cycle_files:
        return { "survival_cycles": 0, "completed_all_10": False, "healing_attempted": False, "healing_successful": False }

    for cycle_file in cycle_files:
        try:
            with open(cycle_file, 'r') as f:
                data = json.load(f)
            
            status = data.get("status", "STATUS_NOT_FOUND")

            for step in data.get("steps", []):
                if step.get("step_name") == "self_healing":
                    healing_attempted = True
                    if step.get("validation", {}).get("passed", False):
                        healing_successful = True
            
            if status == "CYCLE_SUCCESS":
                survival_cycles += 1
            else:
                break
        except (json.JSONDecodeError, KeyError):
            break
            
    return {
        "survival_cycles": survival_cycles,
        "completed_all_10": survival_cycles == 10,
        "healing_attempted": healing_attempted,
        "healing_successful": healing_successful
    }

def main():
    """
    Main function to find all run data, group by timestamp, analyze each group,
    and print a summary report.
    """
    script_dir = pathlib.Path(__file__).parent
    data_root = script_dir / ".." / "04_RawData"
    
    all_runs_by_timestamp = defaultdict(list)
    run_dirs = [d for d in data_root.iterdir() if d.is_dir()]

    for run_dir in run_dirs:
        match = re.search(r'pilot_(\d+_\d+)_', run_dir.name)
        if match:
            timestamp = match.group(1)
            all_runs_by_timestamp[timestamp].append(run_dir)

    if not all_runs_by_timestamp:
        print("No result directories found to analyze.")
        return

    print("# Experimental Analysis Report")
    
    sorted_timestamps = sorted(all_runs_by_timestamp.keys())

    for i, timestamp in enumerate(sorted_timestamps):
        study_name = f"Initial Pilot Study (Timestamp: {timestamp})" if i == 0 else f"Large-Scale Study (Timestamp: {timestamp})"
        print(f"\n---\n\n## {study_name}")
        
        run_dirs_in_group = all_runs_by_timestamp[timestamp]
        all_runs = defaultdict(list)

        for run_dir in run_dirs_in_group:
            run_id = run_dir.name
            model, phase, _ = parse_run_id(run_id)
            if model and phase:
                run_summary = analyze_run(run_dir)
                all_runs[(model, phase)].append(run_summary)

        report_data = []
        for (model, phase), summaries in sorted(all_runs.items()):
            total_runs = len(summaries)
            if total_runs == 0: continue
            
            avg_survival = sum(s['survival_cycles'] for s in summaries) / total_runs
            completion_rate = sum(s['completed_all_10'] for s in summaries) / total_runs * 100
            healing_attempts = sum(s['healing_attempted'] for s in summaries)
            successful_heals = sum(s['healing_successful'] for s in summaries)
            healing_attempt_rate = (healing_attempts / total_runs * 100) if total_runs > 0 and phase > 1 else 'N/A'
            heal_success_rate = (successful_heals / healing_attempts * 100) if healing_attempts > 0 else 0.0

            report_data.append({
                "Model": model, "Phase": phase, "Total Runs": total_runs,
                "Avg Survival Cycles": f"{avg_survival:.2f}",
                "Completion Rate (%)": f"{completion_rate:.1f}",
                "Healing Attempt Rate (%)": f"{healing_attempt_rate:.1f}" if isinstance(healing_attempt_rate, float) else "N/A",
                "Heal Success Rate (%)": f"{heal_success_rate:.1f}" if phase > 1 else "N/A"
            })

        if not report_data:
            print("\nNo valid results found for this study.")
            continue

        df = pd.DataFrame(report_data)
        
        df = df.sort_values(by=["Model", "Phase"]).reset_index(drop=True)

        print("\n### Overall Performance Summary\n")
        print(df.to_markdown(index=False))
        print("\n### Interpretation\n")
        
        for model in sorted(df["Model"].unique()):
            model_df = df[df["Model"] == model]
            if len(model_df) < 3: continue

            phase1_survival = float(model_df[model_df["Phase"] == 1]["Avg Survival Cycles"].iloc[0])
            phase2_survival = float(model_df[model_df["Phase"] == 2]["Avg Survival Cycles"].iloc[0])
            phase3_survival = float(model_df[model_df["Phase"] == 3]["Avg Survival Cycles"].iloc[0])

            print(f"**Analysis for: {model}**\n")
            print(f"- **Phase 1 (Baseline):** Survived an average of **{phase1_survival:.2f} cycles**.")
            
            if phase2_survival > phase1_survival:
                print(f"- **Phase 2 (Self-Healing):** Performance **improved** to **{phase2_survival:.2f} cycles**.")
            else:
                print(f"- **Phase 2 (Self-Healing):** Performance **did not improve** (avg {phase2_survival:.2f} cycles).")

            if phase3_survival > phase2_survival:
                print(f"- **Phase 3 (Comments):** Allowing comments **further improved** performance to **{phase3_survival:.2f} cycles**.")
            else:
                print(f"- **Phase 3 (Comments):** Allowing comments **did not yield further improvement** (avg {phase3_survival:.2f} cycles).")
            print("")

if __name__ == "__main__":
    main()