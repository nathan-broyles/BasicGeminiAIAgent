import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file in a specified directory relative to the working directory, with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional arguments to pass to the Python file",
            ),
        },
        required=["working_directory", "file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        # Get absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)

        # Construct the full path to the target file
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Check if target_file falls within the absolute working_directory path
        valid_target_file = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs

        # If the target file is outside the working directory, return error
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]
        if args:
            command.extend(args)

        result = subprocess.run(command, stdout=True, text=True, stderr=True, timeout=30)

        output = ""

        if result.returncode != 0:
            output += f'Error: Process exited with code {result.stderr}'

        if result.stdout and result.stderr is None:
            output += f'No output produced'

        else:
            output += f'STDOUT:{result.stdout}\nSTDERR:\n{result.stderr}'

        return output

    except Exception as e:
        return f"Error: {str(e)}"