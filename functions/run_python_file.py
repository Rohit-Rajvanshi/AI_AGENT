import os
import subprocess
from google.genai import types





def run_python_file(working_directory, file_path, args=None):
     try:
        working_directory_ab_path = os.path.abspath(working_directory)

        target_file_path = os.path.normpath(os.path.join(working_directory_ab_path , file_path))
        if os.path.isfile(target_file_path) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        valid_target_file = os.path.commonpath([working_directory_ab_path,target_file_path]) == working_directory_ab_path
        if valid_target_file == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
        
        command =["python", target_file_path]
        if args:
            command.extend(args)
        final_object = subprocess.run(command , capture_output=True ,text=True ,timeout=30 , cwd=working_directory_ab_path)
        final_output=""
        if final_object.returncode != 0:
            final_output += f"Process exited with code {final_object.returncode}\n"
    
        if final_object.stdout:
            stdout_output= f'STDOUT: {final_object.stdout}'
            final_output+= stdout_output
        if final_object.stderr:
            stderr_output= f'STDERR: {final_object.stderr}'
            final_output +=stderr_output
        if not final_output:
            return "No output produced"

        return final_output
    
     except Exception as e:
        return f"Error: executing Python file: ({e})"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes python files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file_path to find the file from and then run it ",),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                )
            )
            
        },
    ),
)



         
