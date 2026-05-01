import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    # 1. Setup absolute paths
    abs_working_dir = os.path.abspath(working_directory)
    # Combine first to ensure we are looking in the right place
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))
    
    try:
        # 2. Security: Path Validation
        if os.path.commonpath([abs_working_dir]) != os.path.commonpath([abs_working_dir, abs_file_path]):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # 3. Validation: Exists and is a file
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        # 4. Validation: File extension
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        # 5. Build Command
        command = ["python", abs_file_path]
        if args:
            command.extend(args)

        # 6. Execute Subprocess
        result = subprocess.run(
            command,
            cwd=abs_working_dir, # Run from the context of the working dir
            capture_output=True,
            text=True,
            timeout=30
        )

        # 7. Format Output
        output_parts = []
        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")
        
        if not result.stdout and not result.stderr:
            output_parts.append("No output produced")
        else:
            if result.stdout:
                output_parts.append(f"STDOUT: {result.stdout.strip()}")
            if result.stderr:
                output_parts.append(f"STDERR: {result.stderr.strip()}")

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"










