# Iterative Self-Healing Benchmark

This repository contains the benchmark and results for a study on the iterative self-healing capabilities of large language models.

## Overview

This project investigates the ability of language models to correct their own errors over multiple iterations. The benchmark is designed to assess how well models can "self-heal" when presented with a problem, an initial solution, and subsequent opportunities to refine that solution.

The core of this benchmark is a multi-phase study where models are subjected to different conditions and their performance is tracked across various tasks.

## Methodology

The benchmark is divided into multiple phases (Phase 01 through Phase 12). Each phase represents a different experimental setup, prompt engineering technique, or model being tested. The goal is to measure the model's ability to converge on a correct solution over a series of cycles.

The different phases explore various aspects of self-healing, including:
-   **Guided Commenting (Phase 4):** Investigating the effect of generating comments before code.
-   **Self-Correction (Phase 6):** Explicitly prompting the model to correct its previous output.
-   **Analysis-driven Code Generation (Phase 8):** Having the model analyze a problem before generating code.

## How to Run the Benchmark

1.  **Setup Environment:**
    -   Install required Python packages: `pip install -r requirements.txt`.
    -   Ensure you have access to the necessary language models.

2.  **Run a Study:**
    -   The main scripts for running the studies for each phase are located in the `03_Scripts/` directory.
    -   For example, to run the Phase 10 study, you can execute: `bash 03_Scripts/run_phase10_study.sh`.
    -   Each `run_phase*_study.sh` script will execute the corresponding `run_phase*_cycle.py` script for a number of runs.

3.  **Analyze Results:**
    -   Raw data from the runs is stored in the `04_RawData/` directory.
    -   Analysis scripts like `aggregate_results.py` in `03_Scripts/` can be used to process the raw data.
    -   Final reports are located in the `05_Reports/` directory.

## Project Structure

A detailed description of each file and directory can be found in `FILE_DESCRIPTIONS.md`.

## Citation

If you use this benchmark or the "Scaffolding Trinity" methodology in your research, please cite it as follows:

> Miyata, F. (2026). Scaffolding Trinity for Deterministic LLM Code Generation. Zenodo. https://doi.org/10.5281/zenodo.18678188

- **01_TestDefinitions/**: Contains the test definitions for the benchmark tasks.
-   **02_Prompts/**: Contains the prompt templates used for the different phases.
-   **03_Scripts/**: Contains the scripts for running the experiments and analyzing the results.
-   **04_RawData/**: Contains the raw output data from the benchmark runs.
-   **05_Reports/**: Contains generated reports and summaries of the findings.
-   **06_References/**: Contains reference materials.
-   **Phase11/** and **Phase12/**: Contain materials for upcoming or ongoing phases of the study.
