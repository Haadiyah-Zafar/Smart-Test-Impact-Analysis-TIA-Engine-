import pytest
from read_coverage import extract_coverage_map
from diff_parser import get_changed_lines
from engine import get_impacted_tests

def pytest_addoption(parser):
    """Adds a custom command line flag to pytest."""
    parser.addoption(
        "--tia", action="store_true", default=False, help="Enable Test Impact Analysis"
    )

def pytest_collection_modifyitems(session, config, items):
    """Filters tests based on TIA if the --tia flag is provided."""
    # Only run the engine if the user explicitly types `pytest --tia`
    if not config.getoption("--tia"):
        return

    cov_map = extract_coverage_map()
    changes = get_changed_lines()
    
    # If no coverage map exists yet, we MUST run all tests to generate it.
    if not cov_map:
        print("\n[TIA] No coverage data found. Running all tests to build the map.")
        return
        
    impacted_tests = get_impacted_tests(cov_map, changes)
    
    kept_items = []
    deselected_items = []
    
    for item in items:
        # Check if the test function name is in our impacted tests list
        if item.name in impacted_tests:
            kept_items.append(item)
        else:
            deselected_items.append(item)
            
    # Update the items list in-place (pytest requires this)
    items[:] = kept_items
    
    # Tell pytest to report the deselected items
    if deselected_items:
        config.hook.pytest_deselected(items=deselected_items)
