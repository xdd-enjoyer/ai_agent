import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        full_path = os.path.join(abs_path, file_path)
        target_dir = os.path.normpath(full_path)
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", full_path]
        if args is not None:
            command.extend(args)
        completed = subprocess.run(command, capture_output=True, timeout=30, text=True )
        output = ""
        if completed.returncode != 0:
            output += f"\n Process exited with return code {completed.returncode}"
        if completed.stderr == "" and completed.stdout == "":
            output += " No output produced"
        else:
            output += f"\n STDOUT: {completed.stdout}"
            output += f"\n STDERR: {completed.stderr}"
    except Exception as e:
        return f"Error: executing Python file: {e}"
    return output

