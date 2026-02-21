import os 
from google.genai import types
def write_file(working_directory, file_path, content):
    abs_working_path = os.path.abspath(working_directory)
    target_path = os.path.normpath(os.path.join(abs_working_path,file_path))
    # print('target path : ',target_path)
    valid_target_path = os.path.commonpath([abs_working_path,target_path]) == abs_working_path
    # print('valid path : ',valid_target_path)
    if not valid_target_path:
        error_message = f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        print(error_message)
        return error_message
    if os.path.isdir(target_path):
        error_message = f'Error: Cannot write to "{file_path}" as it is a directory'
        print(error_message)
        return error_message
    # if not os.path.isfile(target_path):
    #     error_message = f'Error: File not found or is not a regular file: "{file_path}"'
    #     print(error_message)
    #     return error_message
    parent_dir = os.path.dirname(target_path)
    # print('parent_dir : ',parent_dir)
    try:
        os.makedirs(parent_dir,exist_ok=True)
        with open(target_path,'w') as f: 
            f.write(content)
            message = f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
            print(message)
            return message
    except Exception as e : 
        print(f"Error: {e}")

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the contents to a file with path of file_path that is relative to the working_directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path that we want to read the content of, relative to the working directory",
            ),
             "content": types.Schema(
                type=types.Type.STRING,
                description="The content that will be written in the file",
            ),
        },
    ),
)
