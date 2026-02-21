import os 
from consts import MAX_READ_CHARS
from google.genai import types
#get the file content but contain to the working directory 
def get_file_content(working_directory,file_path='.'): 
    abs_working_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_working_path,file_path))
    # print('target path : ',target_path)
    valid_target_path = os.path.commonpath([abs_working_path,target_path]) == abs_working_path
    # print('valid path : ',valid_target_path)
    if not valid_target_path:
        error_message = f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        print(error_message)
        return error_message
    if not os.path.isfile(target_path):
        error_message = f'Error: File not found or is not a regular file: "{file_path}"'
        print(error_message)
        return error_message
    try: 
        with open(target_path,'r') as f: 
            content = f.read(MAX_READ_CHARS)
            extra_char = f.read(1)
            if extra_char != "":
                content += f'[...File "{target_path}" truncated at {MAX_READ_CHARS} characters]'
            print(content)
            return content  
    except Exception as e : 
        print(f"Error: {e}")
        return e 

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the file content from a path relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path that we want to read the content of, relative to the working directory",
            ),
        },
    ),
)