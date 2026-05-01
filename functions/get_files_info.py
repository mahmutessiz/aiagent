import os

def get_files_info(working_directory, directory="."):
    try:
        # 1. Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # 2. Construct and normalize target path
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # 3. Security check: Common path must be the working directory
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # 4. Existence check
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        # 5. List items and collect metadata
        items = os.listdir(target_dir)
        lines = []
        for item in items:
            item_path = os.path.join(target_dir, item)
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            lines.append(f"- {item}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(lines)

    except Exception as e:
        return f"Error: {str(e)}"








