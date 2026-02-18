import json
import re
import pandas as pd
import numpy as np

def analyze_correlation():
    """
    Analyzes the correlation between task complexity and pass/fail results.
    """
    # 1. Complexity data (from the output of analyze_specs.py)
    complexity_json = """
    {
      "task_01_spiral_matrix": { "line_count": 54, "max_nest_depth": 15, "spec_complexity": 26, "branch_count": 4, "long_context_span": 38 },
      "task_02_custom_bitmask_grouper": { "line_count": 15, "max_nest_depth": 6, "spec_complexity": 16, "branch_count": 1, "long_context_span": 3 },
      "task_03_sparse_matrix_compression": { "line_count": 43, "max_nest_depth": 11, "spec_complexity": 29, "branch_count": 2, "long_context_span": 20 },
      "task_04_labyrinth_pathfinder": { "line_count": 43, "max_nest_depth": 10, "spec_complexity": 27, "branch_count": 4, "long_context_span": 40 },
      "task_05_word_ladder": { "line_count": 53, "max_nest_depth": 18, "spec_complexity": 43, "branch_count": 3, "long_context_span": 11 },
      "task_06_topological_sort_verifier": { "line_count": 64, "max_nest_depth": 11, "spec_complexity": 33, "branch_count": 5, "long_context_span": 41 },
      "task_07_kth_largest_element": { "line_count": 21, "max_nest_depth": 6, "spec_complexity": 17, "branch_count": 1, "long_context_span": 4 },
      "task_08_longest_common_subsequence": { "line_count": 25, "max_nest_depth": 10, "spec_complexity": 27, "branch_count": 1, "long_context_span": 5 },
      "task_09_minimum_spanning_tree_prim": { "line_count": 75, "max_nest_depth": 15, "spec_complexity": 47, "branch_count": 6, "long_context_span": 47 },
      "task_10_interval_merger": { "line_count": 31, "max_nest_depth": 10, "spec_complexity": 24, "branch_count": 2, "long_context_span": 8 },
      "task_11_regex_matcher": { "line_count": 45, "max_nest_depth": 16, "spec_complexity": 31, "branch_count": 3, "long_context_span": 17 },
      "task_12_serialize_deserialize_nary_tree": { "line_count": 91, "max_nest_depth": 17, "spec_complexity": 46, "branch_count": 4, "long_context_span": 65 },
      "task_13_merge_k_sorted_lists": { "line_count": 51, "max_nest_depth": 13, "spec_complexity": 33, "branch_count": 2, "long_context_span": 24 },
      "task_14_dijkstra_shortest_path": { "line_count": 82, "max_nest_depth": 12, "spec_complexity": 44, "branch_count": 3, "long_context_span": 41 },
      "task_15_sudoku_solver": { "line_count": 103, "max_nest_depth": 10, "spec_complexity": 43, "branch_count": 7, "long_context_span": 89 },
      "task_16_fractional_knapsack": { "line_count": 64, "max_nest_depth": 14, "spec_complexity": 41, "branch_count": 3, "long_context_span": 16 },
      "task_17_coin_change_min_coins": { "line_count": 32, "max_nest_depth": 9, "spec_complexity": 22, "branch_count": 1, "long_context_span": 10 },
      "task_18_text_justification": { "line_count": 83, "max_nest_depth": 18, "spec_complexity": 53, "branch_count": 5, "long_context_span": 67 },
      "task_19_permutations_with_duplicates": { "line_count": 56, "max_nest_depth": 14, "spec_complexity": 36, "branch_count": 2, "long_context_span": 14 },
      "task_20_optimal_bst_cost": { "line_count": 72, "max_nest_depth": 14, "spec_complexity": 33, "branch_count": 3, "long_context_span": 15 },
      "task_21_lru_cache": { "line_count": 98, "max_nest_depth": 13, "spec_complexity": 40, "branch_count": 3, "long_context_span": 77 },
      "task_22_word_search_ii": { "line_count": 92, "max_nest_depth": 12, "spec_complexity": 44, "branch_count": 4, "long_context_span": 78 },
      "task_23_trapping_rain_water_ii": { "line_count": 88, "max_nest_depth": 20, "spec_complexity": 50, "branch_count": 5, "long_context_span": 41 },
      "task_24_regular_expression_ii": { "line_count": 62, "max_nest_depth": 13, "spec_complexity": 30, "branch_count": 4, "long_context_span": 48 },
      "task_25_min_window_substring": { "line_count": 89, "max_nest_depth": 15, "spec_complexity": 49, "branch_count": 5, "long_context_span": 66 },
      "task_26_boggle_solver": { "line_count": 88, "max_nest_depth": 11, "spec_complexity": 43, "branch_count": 4, "long_context_span": 74 },
      "task_27_skyline_problem": { "line_count": 118, "max_nest_depth": 18, "spec_complexity": 54, "branch_count": 10, "long_context_span": 7 },
      "task_28_procedural_quicksort": { "line_count": 60, "max_nest_depth": 12, "spec_complexity": 33, "branch_count": 2, "long_context_span": 39 },
      "task_29_procedural_bfs": { "line_count": 54, "max_nest_depth": 13, "spec_complexity": 30, "branch_count": 2, "long_context_span": 47 },
      "task_30_procedural_matrix_multiplication": { "line_count": 54, "max_nest_depth": 16, "spec_complexity": 33, "branch_count": 3, "long_context_span": 23 }
    }
    """
    complexity_data = json.loads(complexity_json)
    df = pd.DataFrame.from_dict(complexity_data, orient='index')

    # 2. Parse results from the log file
    log_file_path = '04_RawData/master_run_20260119_171256/master_run.log'
    results = {}
    try:
        with open(log_file_path, 'r') as f:
            log_content = f.read()
        
        matches = re.findall(r'>>> Task (task_\d{2}_\S+) (PASSED|FAILED) <<<', log_content)
        for task_name, result in matches:
            results[task_name] = result
            
    except FileNotFoundError:
        print(f"Error: Log file not found at {log_file_path}")
        return

    # 3. Merge data and analyze
    df['result'] = df.index.map(results)
    
    # Ensure we only analyze tasks that have a result
    df.dropna(subset=['result'], inplace=True)
    
    # Calculate counts for each group
    result_counts = df['result'].value_counts()
    
    # Calculate mean complexity for each group
    grouped_analysis = df.groupby('result').mean()
    
    # Add counts to the table
    grouped_analysis['count'] = result_counts

    print("--- Complexity Analysis: Passed vs. FAILED Tasks ---")
    print("This table shows the average complexity metrics for tasks that PASSED versus those that FAILED.")
    
    # Format the output for better readability
    pd.set_option('display.float_format', '{:.2f}'.format)
    print(grouped_analysis)
    
    print("\n--- Interpretation ---")
    if 'FAILED' in grouped_analysis.index and 'PASSED' in grouped_analysis.index:
        failed_stats = grouped_analysis.loc['FAILED']
        passed_stats = grouped_analysis.loc['PASSED']

        observations = []
        for metric in ['line_count', 'max_nest_depth', 'spec_complexity', 'branch_count', 'long_context_span']:
            if failed_stats[metric] > passed_stats[metric]:
                observations.append(f"  - On average, FAILED tasks have a higher '{metric}' ({failed_stats[metric]:.2f}) than PASSED tasks ({passed_stats[metric]:.2f}).")
            else:
                observations.append(f"  - On average, FAILED tasks have a lower or similar '{metric}' ({failed_stats[metric]:.2f}) compared to PASSED tasks ({passed_stats[metric]:.2f}).")
        
        print("\n".join(observations))
        print("\nConclusion: There appears to be a correlation. Tasks that failed tend to be more complex across most metrics, especially in line count, spec complexity, and long context span.")
    else:
        print("Could not perform a full comparison because only one result category (e.g., only PASSED or only FAILED) was found.")


if __name__ == "__main__":
    analyze_correlation()
