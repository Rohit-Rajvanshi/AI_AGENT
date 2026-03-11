from config import *
import os
from google.genai import types




def get_file_content(working_directory, file_path):
    try:
        working_directory_ab_path = os.path.abspath(working_directory)

        target_file_path = os.path.normpath(os.path.join(working_directory_ab_path , file_path))
        if os.path.isfile(target_file_path) == False:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        valid_target_file = os.path.commonpath([working_directory_ab_path,target_file_path]) == working_directory_ab_path
        if valid_target_file == False:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        with open(target_file_path) as file:
            content = file.read(MAX_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
            
    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a file upto 10,000 characters",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to list the contents from ",
            ),
        },
    ),
)

