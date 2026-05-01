import os

def write_file(working_directory, file_path, content):
    # 1. Resolve the absolute path of the working directory
    abs_working_dir = os.path.abspath(working_directory)
    
    # 2. Join them FIRST, then get the absolute path of the target
    # This ensures "lorem.txt" is treated as "calculator/lorem.txt"
    full_target_path = os.path.join(abs_working_dir, file_path)
    abs_file_path = os.path.abspath(full_target_path)

    try:
        # 3. Path Validation (Security)
        # Use commonpath to ensure the resolved path is still inside the base
        if os.path.commonpath([abs_working_dir]) != os.path.commonpath([abs_working_dir, abs_file_path]):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        # 4. Directory Check
        if os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # 5. Create parent directories
        os.makedirs(os.path.dirname(abs_file_path), exist_ok=True)

        # 6. Write the file
        with open(abs_file_path, 'w', encoding="utf-8") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"  
