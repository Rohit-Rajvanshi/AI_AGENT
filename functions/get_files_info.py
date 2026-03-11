import os 
from google.genai import types


def get_files_info(working_directory, directory="."):
    
    try:
        working_directory_ab_path = os.path.abspath(working_directory)

        target_dir = os.path.normpath(os.path.join(working_directory_ab_path , directory))
        if os.path.isdir(target_dir) == False:
            return f'Error: "{directory}" is not a directory'
        valid_target_dir = os.path.commonpath([working_directory_ab_path,target_dir]) == working_directory_ab_path

        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
        directory_content = os.listdir(target_dir)
        item_list=[]
        for item in directory_content:
            item_path = (os.path.normpath(os.path.join(target_dir , item)))
            item_size = os.path.getsize(item_path)
            item_list.append(f"- {item}: file_size={item_size}, is_dir={os.path.isdir(item_path)}")
        items_string = "\n".join(item_list)
        return items_string
    except Exception as e:
        return f"Error: {e}"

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
    
    



