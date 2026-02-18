import json
import re
import pandas as pd
import numpy as np

def find_low_complexity_failures():
    """
    Finds tasks that failed despite having low complexity metrics.
    """
    # 1. Complexity data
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

    # 2. Parse results from the specified log file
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

    # 3. Merge data and filter for failures
    df['result'] = df.index.map(results)
    failed_tasks = df[df['result'] == 'FAILED'].copy()
    
    if failed_tasks.empty:
        print("No FAILED tasks found in this run.")
        return

    print("--- Outlier Analysis: FAILED Tasks with Low Complexity ---")
    print("The following tables show the 5 FAILED tasks that are the 'simplest' for each metric.\n")
    
    # Format the output for better readability
    pd.set_option('display.float_format', '{:.0f}'.format)
    
    metrics_to_sort_by = ['line_count', 'spec_complexity', 'max_nest_depth', 'branch_count', 'long_context_span']
    
    for metric in metrics_to_sort_by:
        print(f"--- Sorted by: {metric} (Ascending) ---")
        sorted_df = failed_tasks.sort_values(by=metric, ascending=True)
        print(sorted_df.head(5))
        print("\n" + "="*80 + "\n")

if __name__ == "__main__":
    find_low_complexity_failures()
