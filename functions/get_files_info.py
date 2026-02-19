import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_file_info(working_directory, directory="."):
    try:
        # Get absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # Construct the full path to the target directory
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        
        # Check if target_dir falls within the absolute working_directory path
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        
        # If the target directory is outside the working directory, return error
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        result_lines = []
        
        for item_name in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item_name)
            
            # Get file size and check if it's a directory
            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            
            # Format the line
            line = f"- {item_name}: file_size={file_size} bytes, is_dir={is_dir}"
            result_lines.append(line)
        
        # Join all lines with newlines and return
        return "\n".join(result_lines)
    
    except Exception as e:
        return f"Error: {str(e)}"