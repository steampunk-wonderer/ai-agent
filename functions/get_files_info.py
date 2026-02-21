import os 
import sys 
from google.genai import types
def get_files_info(working_directory, directory="."):
    try: 
        abs_working_directory = os.path.abspath(working_directory)
        target_dir = os.path.join(abs_working_directory,directory)
        norm_target_dir = os.path.normpath(target_dir)
        # current_workind_directory = os.getcwd()
        # print("working_directory",working_directory)
        # print("abs working directory : ",abs_working_directory)
        # print('directory: ',directory)
        # print("target_dir : " ,target_dir)
        # print("norm target dir : ",norm_target_dir)
        result_string = ''
        # basename = os.path.basename(norm_target_dir)
        if norm_target_dir == abs_working_directory: 
            result_string += "Result for current directory:\n"
        else: 
            result_string += f"Result for '{directory}' directory\n"
        valid_target_dir = os.path.commonpath([abs_working_directory,norm_target_dir]) == abs_working_directory
        # print('valid target dir ',valid_target_dir)
        if not os.path.isdir(norm_target_dir):
            error_message = f'  Error: "{directory}" is not a directory'
            result_string += error_message
            print(result_string)
            return error_message
        if valid_target_dir == False : 
            error_message = f'  Error: Cannot list "{directory}" as it is outside the permitted working directory'
            result_string += error_message
            print(result_string)
            return error_message
        #if all the checks pass i will list the files and dirst inside the target dir 
        items = os.listdir(norm_target_dir)
        for i,item in enumerate(items) : 
            local_string = f'   - {item}:'
            #create the new path pointing to the current file-dir 
            current_path = os.path.normpath(os.path.join(norm_target_dir,item))
            size = os.path.getsize(current_path)
            local_string += f"file_size={size} bytes, "
            current_is_dir = os.path.isdir(current_path)
            local_string += f"is_dir={current_is_dir}"
            result_string += local_string 
            if i != len(items)-1 : 
                result_string += '\n'
        print(result_string)
        return result_string
    except Exception as e : 
        print(f"Error: {e}")
        return e 

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
