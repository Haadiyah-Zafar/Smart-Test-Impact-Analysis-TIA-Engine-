from read_coverage import extract_coverage_map
from diff_parser import get_changed_lines

def get_impacted_tests(coverage_map, changed_lines):
    """
    Takes the coverage map and changed lines, returns a set of tests to run.
    """
    impacted_tests = set()
    
    # Loop through all files that have changed in our git diff
    for file_name, lines_changed in changed_lines.items():
        
        # Check if we have coverage data for this file
        if file_name in coverage_map:
            
            # For every exact line that changed
            for line_num in lines_changed:
                
                # Check if this exact line exists in our coverage map
                if line_num in coverage_map[file_name]:
                    
                    # If it does, grab the tests that touch it!
                    tests = coverage_map[file_name][line_num]
                    for test in tests:
                        impacted_tests.add(test)
                        
    return impacted_tests

if __name__ == "__main__":
    print("1. Reading Coverage Map...")
    # NOTE: Since we haven't run pytest in this new terminal session,
    # it will read the hidden .coverage file we generated back in Phase 2!
    cov_map = extract_coverage_map()
    
    print("\n2. Parsing Git Diff...")
    changes = get_changed_lines()
    print(f"Detected changes: {changes}")
    
    print("\n3. Calculating Intersection...")
    tests_to_run = get_impacted_tests(cov_map, changes)
    
    print(f"\n============================")
    print(f"RESULT: TESTS TO RUN")
    print(f"============================")
    print(list(tests_to_run))
