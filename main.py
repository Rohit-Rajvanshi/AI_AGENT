
import os
import sys
from dotenv import load_dotenv
import argparse
from prompts import system_prompt
from functions.get_file_contents import *
from functions.get_files_info import *
from functions.write_file import *
from functions.run_python_file import *
from call_functions import call_function


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("api key not found")

from google import genai
client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str ,help="User Prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()


from google.genai import types

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
available_functions = types.Tool(
    function_declarations=[schema_get_files_info,schema_get_file_content,schema_run_python_file,schema_write_file]
)

for _ in range(20):

    response = client.models.generate_content(model='gemini-2.5-flash', contents=messages , 
                config=types.GenerateContentConfig(system_instruction=system_prompt , 
                temperature=0, tools=[available_functions]
                ))

    if response.candidates:
        for resp in response.candidates:
            if resp.content:
                messages.append(resp.content)



    if response.usage_metadata is None:
        raise RuntimeError("failed API request")
    elif response.usage_metadata is not None and args.verbose==True: 
        print(f"User prompt: {args.user_prompt}")
        print (f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print (f"Response tokens: {response.usage_metadata.candidates_token_count}")
    if response.function_calls:
        function_results=[]
        for function_call in response.function_calls:
            function_call_result = call_function(function_call , args.verbose)
            if  not function_call_result.parts:
                raise Exception("Error")
            if function_call_result.parts[0].function_response == None :
                raise Exception("Error")
            if function_call_result.parts[0].function_response.response == None :
                raise Exception("Error") 
            function_results.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response.get('result')}")
        if function_results:
            messages.append(types.Content(role="user", parts=function_results))
                
    else:
        print(f"Response:\n{response.text}")
        sys.exit(0)
    
print("Maximum iterations reached")
sys.exit(1)




