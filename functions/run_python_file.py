import os 
import sys 
import subprocess
from google.genai import types
def run_python_file(working_directory, file_path, args=None):
    try: 
        working_dir_abs_path = os.path.abspath(working_directory)
        # print('working dir abs path ',working_dir_abs_path)
        target_path = os.path.normpath(os.path.join(working_dir_abs_path,file_path))
        # print('target path:',target_path)
        valid_target_path = os.path.commonpath([working_dir_abs_path,target_path]) == working_dir_abs_path
        # print('valid target path ',valid_target_path)
        if not valid_target_path: 
            error_message = f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            print(error_message)
            return error_message
        if not os.path.isfile(target_path):
            error_message = f'Error: "{file_path}" does not exist or is not a regular file'
            print(error_message)
            return error_message
        name , ext = os.path.splitext(target_path)
        # print('name : ',name)
        # print('ext',ext)
        if ext != '.py': 
            error_message = f'Error: "{file_path}" is not a Python file'
            print(error_message)
            return error_message
        command = [sys.executable,target_path]
        if args : 
            command.extend(args)
        # print('sys.executable',sys.executable)
        
        result = subprocess.run(
            command,
            cwd=os.path.dirname(target_path),
            capture_output=True,
            text=True,
            timeout=30
        )
        # print('result: ',result)
        return_code = result.returncode
        stdout = result.stdout
        stderr = result.stderr
        if return_code != 0 : 
            message = f"Process exited with code {return_code}"
            print(message)
            return message
        if not stdout and not stderr : 
            message = "No output produced"
            print(message)
            return message 
        parts = []
        if stdout:
            parts.append(f"STDOUT: {stdout}")
        if stderr:
            parts.append(f"STDERR: {stderr}")

        message = "\n".join(parts)
        print(message)
        return message
    except Exception as e: 
        message = f"Error: executing Python file: {e}" 
        print(message)
        return message
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file with path of file_path relative to the wording_directory and returns a message with the results of the output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path that we want to read the content of, relative to the working directory",
            ),
             "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the Python file.",
            ),
        },
    ),
)


