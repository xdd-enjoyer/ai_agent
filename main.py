import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.get_files_info import *
from call_function import * 

import argparse

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("no API key")
client = genai.Client(api_key=api_key)

messages: list[types.Content] = [
    types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
]


response = client.models.generate_content(
    model="gemini-2.5-flash", 
    contents=messages, 
    config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt
)
)

if response.usage_metadata is None:
    raise RuntimeError("failed API request")

if not response.function_calls:
    print(response.text)

for function_call in response.function_calls:
    print(f"Calling function: {function_call.name}({function_call.args})")

if args.verbose == True:
    print(f"User prompt: {args.user_prompt}")
    print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
    print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
