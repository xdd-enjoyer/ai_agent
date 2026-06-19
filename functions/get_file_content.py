import os
from config import *
from google.genai import types

def get_file_content(working_directory: str, file_path: str) -> str:
    abs_path = os.path.abspath(working_directory)
    full_path = os.path.join(abs_path, file_path)
    target_dir = os.path.normpath(full_path)
    valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
    if not valid_target_dir:
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    with open(full_path, "r") as f:
        content = f.read(MAX_CHARS)
        if f.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'    
    return content

