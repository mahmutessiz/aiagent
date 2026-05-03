from google.genai import types
import os
import subprocess

# 1. READ: Specific for getting content
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specific file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(type=types.Type.STRING, description="Path of the file to read")
        },
        required=["file_path"]
    ),
)

# 2. WRITE: Needs TWO properties (path and content)
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes specific content to a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(type=types.Type.STRING, description="Path where the file will be saved"),
            "content": types.Schema(type=types.Type.STRING, description="The text content to write into the file")
        },
        required=["file_path", "content"]
    ),
)

# 3. RUN: Needs a property to hold the filename
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(type=types.Type.STRING, description="The python file to execute")
        },
        required=["file_path"]
    ),
)

# 4. LIST: Keep as directory
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(type=types.Type.STRING, description="The directory to list")
        },
        required=["directory"]
    ),
)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info, 
        schema_get_file_content, 
        schema_run_python_file, 
        schema_write_file
    ],
)


def get_file_content(file_path, working_directory="."):
    full_path = os.path.join(working_directory, file_path)
    with open(full_path, 'r') as f:
        return f.read()

def get_files_info(directory, working_directory="."):
    full_path = os.path.join(working_directory, directory)
    files = os.listdir(full_path)
    return "\n".join(files)

def write_file(file_path, content, working_directory="."):
    full_path = os.path.join(working_directory, file_path)
    with open(full_path, 'w') as f:
        f.write(content)
    return f"Successfully wrote to {file_path}"

def run_python_file(file_path, working_directory="."):
    full_path = os.path.join(working_directory, file_path)
    
    # Ensure we are using the right path
    if not os.path.exists(full_path):
        return f"Error: File {file_path} not found at {full_path}"

    # Capture BOTH stdout and stderr
    result = subprocess.run(
        ['python3', full_path], 
        capture_output=True, 
        text=True
    )
    
    # Return everything so the LLM can see the result
    return (result.stdout + "\n" + result.stderr).strip()
