from pathlib import Path;
import subprocess;
import sys;

PROJECT_DIR = Path(__file__).parent / "coding_project";

def get_safe_path(file_path):

    """Ensure That The Requested File Is Inside The Coding Project."""

    target = (PROJECT_DIR / file_path).resolve();

    project_root = PROJECT_DIR.resolve();

    try:
        target.relative_to(project_root);

    except ValueError:
        raise ValueError("Access Denied: File Is Outside The Project Folder.");

    if target.suffix != ".py":
        raise ValueError("Only Python Files Are Allowed.");

    return target;

def list_project_files():

    """List Python Files Inside The Coding Project."""

    files = [];

    for file in PROJECT_DIR.rglob("*.py"):

        if "__pycache__" not in file.parts:
            files.append(str(file.relative_to(PROJECT_DIR)));

    return files;

def read_project_file(file_path):

    """Read A Python File From The Coding Project."""

    target = get_safe_path(file_path);

    if not target.is_file():
        return "Error: File Does Not Exist.";

    return target.read_text(encoding="utf-8");

def write_project_file(file_path, new_content):

    """Modify A Python File Only After Human Approval."""

    target = get_safe_path(file_path);

    if not target.is_file():
        return "Error: File Does Not Exist.";

    print("\nProposed Changes:");

    print(f"File: {file_path}");

    print("-" * 50);

    print(new_content);

    print("-" * 50);

    approval = input("Do You Approve These Changes? (yes/no): ");

    if approval.lower().strip() != "yes":
        return "Changes Rejected By The User.";

    target.write_text(new_content, encoding="utf-8");

    return f"Successfully Updated {file_path}.";

def run_python_tests():

    """Run Pytest Inside The Coding Project."""

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-q"],
            cwd=PROJECT_DIR,
            capture_output=True,
            text=True,
            timeout=60
        );

        return {
            "return_code": result.returncode,
            "output": result.stdout,
            "errors": result.stderr
        };

    except subprocess.TimeoutExpired:
        return {
            "return_code": -1,
            "output": "",
            "errors": "Tests Timed Out After 60 Seconds."
        };