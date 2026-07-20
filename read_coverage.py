import coverage
import json
import os

def extract_coverage_map():
    cov_data = coverage.CoverageData()
    cov_data.read()

    dependency_graph = {}
    measured_files = cov_data.measured_files()

    print(f"Measured files: {measured_files}")

    for file_path in measured_files:
        if "test_" in file_path or "calculator.py" not in file_path:
            continue
            
        file_name = os.path.basename(file_path)
        dependency_graph[file_name] = {}
        
        contexts = cov_data.contexts_by_lineno(file_path)
        print(f"Raw contexts for {file_name}: {contexts}")
        
        for line_num, test_contexts in contexts.items():
            clean_tests = []
            for ctx in test_contexts:
                if ctx and "::" in ctx:
                    test_name = ctx.split("::")[-1].split("|")[0]
                    clean_tests.append(test_name)
                    
            if clean_tests:
                dependency_graph[file_name][line_num] = clean_tests
                
    return dependency_graph

if __name__ == "__main__":
    graph = extract_coverage_map()
    print("--- Clean Dependency Graph ---")
    print(json.dumps(graph, indent=2))
