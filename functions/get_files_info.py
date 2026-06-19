import os
from google.genai import types

def get_files_info(working_directory: str, directory: str = ".") -> str:
    abs_path = os.path.abspath(working_directory)
    full_path = os.path.join(abs_path, directory)#
    target_dir = os.path.normpath(full_path)
    valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    if valid_target_dir:
        string_list = []
        print(f'Success: "{directory}" is within the working directory')
        for item in os.listdir(target_dir):
            if os.path.isdir(target_dir):
                file_path = os.path.join(target_dir, item)
                name = item
                size = os.path.getsize(file_path)
                is_directory = os.path.isdir(file_path)
                string_list.append(f"-{name}: file_size={size}, is_dir={is_directory}")

    return "\n".join(string_list)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)