import os
from google.genai import types
from functions.get_files_info import get_file_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file]
)

def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f"Calling function: {function_call.name}")

    function_map = {
        "get_files_info": get_file_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,}
    
    function_name = function_call.name or ""

    if function_name not in function_map:
        return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"error": f"Unknown function: {function_name}"},
            )
        ],
    )
    else:
        args = dict(function_call.args) if function_call.args else {}
        
        # Map schema parameters to function parameters and set working directory
        if function_name == "get_file_content" and "directory" in args:
            # Combine the base working directory with the directory parameter
            base_dir = "./calculator"
            sub_dir = args.pop("directory")
            if sub_dir:
                working_dir = os.path.join(base_dir, sub_dir)
            else:
                working_dir = base_dir
            args["working_directory"] = working_dir
        elif function_name == "write_file":
            # write_file expects working_directory, file_path, and content
            args["working_directory"] = "./calculator"
            if "file" in args:
                args["file_path"] = args.pop("file")
        elif function_name == "run_python_file":
            # run_python_file expects working_directory, file_path, and args
            args["working_directory"] = "./calculator"
            if "file" in args:
                args["file_path"] = args.pop("file")
        else:
            # For other functions that might need working_directory
            args["working_directory"] = "./calculator"
            
        function_result = function_map[function_name](**args)
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
