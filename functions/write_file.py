import os 
from google.genai import types





def write_file(working_directory, file_path, content):
    try:
        working_directory_ab_path = os.path.abspath(working_directory)

        target_file_path = os.path.normpath(os.path.join(working_directory_ab_path , file_path))
        if os.path.isdir(target_file_path) == True:
            return f'Error: Cannot write to "{target_file_path}" as it is a directory'
        valid_target_file = os.path.commonpath([working_directory_ab_path,target_file_path]) == working_directory_ab_path
        if valid_target_file == False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path , "w") as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" {len(content)} characters written'
    
    except Exception as e:
        return f'Error: {e}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Re-writes the content of a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path","content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to find the file and then overwrite it",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
            )
        },
    ),
)