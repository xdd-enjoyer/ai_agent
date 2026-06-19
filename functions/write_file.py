import os
def write_file(working_directory: str, file_path: str, content: str) -> str:
    abs_path = os.path.abspath(working_directory)
    full_path = os.path.join(abs_path, file_path)
    target_dir = os.path.normpath(full_path)
    valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.is_dir(full_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    os.makedirs(full_path, exist_ok=True)
    with open(full_path, "w") as f:
        f.write(content)