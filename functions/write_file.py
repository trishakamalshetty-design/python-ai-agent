import os
from google.genai import types


def write_file(working_directory, file_path, content):
    
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory,file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{file_path}" is not in the working directory' 
    
    parent_dir = os.path.dirname(abs_file_path)
    if not os.path.isdir(parent_dir):
        
        try:
            os.makedirs(parent_dir)
        except Exception as e :
            return f"could not create parent dirs: {parent_dir} = {e}"
        
    
    try:
        with open(abs_file_path,"w" ) as f:
            f.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f'Error: Cannot write to "{file_path},{e}" as it is outside the permitted working directory' 
    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description= "Overwrites an existing file or writes to a new file it its doesnt exists (and creates required parent dirs safely), providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
                "file_path":types.Schema (
                    type=types.Type.STRING,
                    description="The path to the file to write. ",
                ),
                "content":types.Schema (
                    type=types.Type.STRING,
                    description="The contents to write to the file as string. ",
                )
            },
    )
)
