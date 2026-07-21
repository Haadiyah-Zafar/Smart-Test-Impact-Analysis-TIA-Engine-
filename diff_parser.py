import subprocess
import re

def get_changed_lines(base_commit="HEAD~1", target_commit="HEAD"):
    """
    Runs git diff and returns a dictionary of changed lines per file.
    Example output: {'calculator.py': [2, 3]}
    """
    # -U0 forces git to show ZERO lines of context around a change.
    # This means the line numbers it reports are EXACTLY the lines that changed.
    cmd = ["git", "diff", "-U0", base_commit, target_commit]
    
    # We use subprocess to run the raw git command and capture the text output
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    
    changed_lines = {}
    current_file = None
    
    # We read the git diff output line by line
    for line in result.stdout.splitlines():
        if line.startswith("+++ b/"):
            # This line tells us the name of the file being modified
            current_file = line[6:]
            changed_lines[current_file] = []
            
        elif line.startswith("@@"):
            # This is a "Hunk Header". It looks like: @@ -1,2 +3,4 @@
            # The part after the '+' tells us the new starting line number and how many lines were added/changed.
            match = re.search(r'\+([0-9]+)(?:,([0-9]+))?', line)
            
            if match and current_file:
                start_line = int(match.group(1))
                # If only one line changed, there is no comma, so we default to 1 line
                num_lines = int(match.group(2)) if match.group(2) else 1
                
                # Calculate every single line number involved in this change
                for i in range(start_line, start_line + num_lines):
                    changed_lines[current_file].append(i)
                    
    return changed_lines

if __name__ == "__main__":
    changes = get_changed_lines()
    print("--- Detected Code Changes ---")
    print(changes)
