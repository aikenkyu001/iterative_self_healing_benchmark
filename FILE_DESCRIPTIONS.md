# FILE_DESCRIPTIONS.md

This file provides a brief description of each file in the project.

## Root Directory

-   `requirements.txt`: A list of Python dependencies required to run the analysis and testing scripts.

## `01_TestDefinitions/`

Contains the test definitions for the benchmark.

-   **alternating_subsequence_processor/**: Test case for the alternating subsequence processor.
    -   `initial_code.py`: The initial Python code for the task.
    -   `test_runner_semantic.py`: The semantic test runner.
    -   `test_runner.py`: The standard test runner.

## `02_Prompts/`

Contains the prompt templates used to instruct the LLMs.

-   `analyze_only_phase8.prompt`: Prompt for analysis in Phase 8.
-   `code_from_analysis_phase8.prompt`: Prompt to generate code from analysis in Phase 8.
-   `code_to_sigma_lisp.prompt`: Prompt to convert code to Sigma Lisp.
-   `code_with_comments_to_sigma_lisp_short.prompt`: A shorter prompt to convert commented code to Sigma Lisp.
-   `code_with_comments_to_sigma_lisp.prompt`: Prompt to convert commented code to Sigma Lisp.
-   `debug_code_semantic_short.prompt`: A shorter prompt for semantic debugging of code.
-   `debug_code_semantic.prompt`: Prompt for semantic debugging of code.
-   `self_correction_phase6.prompt`: Prompt for self-correction in Phase 6.
-   `spec_to_code_conceptual.prompt`: Prompt for generating code from a conceptual specification.
-   `spec_to_code_phase10.prompt`: Prompt for generating code from a specification in Phase 10.
-   `spec_to_commented_code_short.prompt`: A shorter prompt for generating commented code from a specification.
-   `spec_to_commented_code.prompt`: Prompt for generating commented code from a specification.
-   `template.prompt`: A template for prompts.

## `03_Scripts/`

Contains the core executable scripts for running the benchmark experiments.

-   `aggregate_results.py`: Aggregates results from different runs.
-   `analyze_pilot_results.py`: Analyzes results from the pilot study.
-   `analyze_specs.py`: Script to analyze specifications.
-   `correlate_complexity_and_results.py`: Correlates code complexity with benchmark results.
-   `find_outliers.py`: Script to find outliers in the results.
-   `run_phase10_cycle.py`: Runs a single cycle for Phase 10.
-   `run_phase10_study.sh`: Runs the study for Phase 10.
-   `run_phase4_guided_commenting_cycle.py`: Runs a single cycle for Phase 4.
-   `run_phase4_study.sh`: Runs the study for Phase 4.
-   `run_phase5_cycle.py`: Runs a single cycle for Phase 5.
-   `run_phase5_study.sh`: Runs the study for Phase 5.
-   `run_phase6_cycle.py`: Runs a single cycle for Phase 6.
-   `run_phase6_study.sh`: Runs the study for Phase 6.
-   `run_phase7_cycle.py`: Runs a single cycle for Phase 7.
-   `run_phase7_study.sh`: Runs the study for Phase 7.
-   `run_phase8_cycle.py`: Runs a single cycle for Phase 8.
-   `run_phase8_study.sh`: Runs the study for Phase 8.
-   `run_phase9_cycle.py`: Runs a single cycle for Phase 9.
-   `run_phase9_study.sh`: Runs the study for Phase 9.
-   `run_pilot_study.sh`: Runs the pilot study.
-   `run_single_cycle.py`: Runs a single cycle of the benchmark.
-   `verify_extended_data.py`: Verifies the extended data.

## `05_Reports/`

Contains analysis scripts, generated reports, and summaries of the experimental findings.

-   `Master_Project_Final_Report.md`: The main final report for the project.
-   `archive/`: Archive of older reports.

## `06_References/`

Contains reference materials for the project.

## `Phase11/`

Contains files related to Phase 11 of the experiment.

-   **01_TestDefinitions/**: Test definitions for Phase 11.
-   **02_Prompts/**: Prompts for Phase 11.
-   **03_Scripts/**: Scripts for Phase 11.

## `Phase12/`

Contains files related to Phase 12 of the experiment.

-   **01_TestDefinitions/**: Test definitions for Phase 12.
-   **02_Prompts/**: Prompts for Phase 12.
-   **03_Scripts/**: Scripts for Phase 12.
