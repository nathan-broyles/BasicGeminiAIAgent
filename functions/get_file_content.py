import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a specified file relative to the working directory, up to a maximum number of characters to prevent excessive output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
            "file": types.Schema(
                type=types.Type.STRING,
                description="File path to read content from, relative to the working directory",
            ),
        },
        required=["working_directory", "file"],
    ),
)

MAX_CHARS = 10000

def get_file_content(working_directory, file):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        print(working_dir_abs)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file))
        print(target_file)

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        # If the target directory is outside the working directory, return error
        if not valid_target_file:
            return f'Error: Cannot list "{file}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file}"'

        # Use the validated target_file path, not reconstructed path
        with open(target_file, 'r') as file:
            file_content_string = file.read(MAX_CHARS)
            if file.read(1):
                file_content_string += f'[...File "{file}" truncated at {MAX_CHARS} characters]'
        
        # Return the file content
        return file_content_string
        
    except Exception as e:
        return f"Error reading file: {e}"