import sys
import os
import glob
import re
import json
import argparse
from pathlib import Path

def analyze_spec_file(file_path):
    """
    Analyzes a single spec.sigmalisp file to extract features.
    """
    with open(file_path, 'r') as f:
        content = f.read()
    
    lines = content.splitlines()

    # 1. Line count
    line_count = len(lines)

    # 2. Max nest depth
    max_depth = 0
    current_depth = 0
    for char in content:
        if char == '(':
            current_depth += 1
            if current_depth > max_depth:
                max_depth = current_depth
        elif char == ')':
            current_depth -= 1

    # 3. Spec complexity (unique built-in functions)
    functions = set(re.findall(r'\(\s*([a-zA-Z_+\-/*%<>=!][a-zA-Z0-9_+\-/*%<>=!]*)', content))
    complexity = len(functions)

    # 4. Branch count (number of 'if' statements)
    branch_count = content.count('(if')

    # 5. Long context span (max distance between var definition and last use)
    definitions = {}
    last_uses = {}
    
    # First pass: find all definitions
    for i, line in enumerate(lines):
        # Find (let ((var ...)) ...)
        m_let = re.findall(r'\(let\s*\(\s*\(([^)\s]+)', line)
        for var_name in m_let:
            if var_name not in definitions:
                definitions[var_name] = i
        
        # Find (defun name (arg1 arg2) ...)
        m_fun = re.search(r'\(\s*defun\s+[^\s\)]+\s*\((.*?)\)', line)
        if m_fun:
            args_str = m_fun.group(1)
            arg_names = args_str.split()
            for arg in arg_names:
                if arg not in definitions:
                    definitions[arg] = i
    
    # Second pass: find last uses
    for i, line in enumerate(lines):
        for var in definitions.keys():
            # Use word boundaries to avoid matching substrings
            if re.search(r'\b' + re.escape(var) + r'\b', line):
                last_uses[var] = i
                
    # Calculate max span
    max_span = 0
    for var, def_line in definitions.items():
        use_line = last_uses.get(var, def_line)
        span = use_line - def_line
        if span > max_span:
            max_span = span

    return {
        "line_count": line_count,
        "max_nest_depth": max_depth,
        "spec_complexity": complexity,
        "branch_count": branch_count,
        "long_context_span": max_span,
    }

def main():
    """
    Main function to analyze spec files from a given path (file or directory)
    and print a JSON summary.
    """
    parser = argparse.ArgumentParser(
        description="Analyze .sigmalisp spec files for complexity. "
                    "Accepts a file path or a directory path."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default="01_TestDefinitions",
        help="Path to a specific spec.sigmalisp file or a directory containing them (defaults to 01_TestDefinitions)."
    )
    args = parser.parse_args()

    target_path = Path(args.path)
    spec_files = []

    if not target_path.exists():
        print(f"Error: Path does not exist: {target_path}", file=sys.stderr)
        sys.exit(1)

    if target_path.is_dir():
        spec_files = sorted(target_path.rglob("spec.sigmalisp"))
    elif target_path.is_file():
        # Allow any file name as long as it's a file, but typically it should be spec.sigmalisp
        spec_files = [target_path]

    if not spec_files:
        print(f"No 'spec.sigmalisp' files found in: {target_path}", file=sys.stderr)
        sys.exit(1)

    results = {}
    for file_path in spec_files:
        task_name = file_path.parent.name
        try:
            features = analyze_spec_file(file_path)
            results[task_name] = features
        except Exception as e:
            print(f"Error analyzing file {file_path}: {e}", file=sys.stderr)

    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()