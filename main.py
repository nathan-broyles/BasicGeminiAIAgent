import os
import argparse
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_functions import call_function, available_functions


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("Missing GEMINI_API_KEY environment variable")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="AgentChatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

if args.verbose:
    print(f"User prompt: {args.user_prompt}")

for _ in range(20):

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=messages, config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]),
    )

    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if response.usage_metadata is None:
        raise RuntimeError("API request failed - no usage metadata available")

    if args.verbose:
        print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
        print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
    if response.function_calls:
        print("Function calls:")
        called_functions = set()
        function_list_results = []
        for function_call in response.function_calls:
            
            call_id = f"{function_call.name}:{str(dict(function_call.args) if function_call.args else {})}"
            
            if call_id in called_functions:
                print(f"Skipping duplicate function call: {function_call.name}({function_call.args})")
                continue
                
            called_functions.add(call_id)
            
            function_call_result = call_function(function_call, verbose=args.verbose)
            if not function_call_result.parts:
                raise RuntimeError("Function call result is missing parts")
            if function_call_result.parts[0].function_response is None:
                raise RuntimeError("Function call result part is missing function response")
            if function_call_result.parts[0].function_response.response is None:
                raise RuntimeError("Function call result part is missing function response content")
            else:
                function_list_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        if function_list_results:
            messages.append(types.Content(role="user", parts=function_list_results))
    else:
        print(f'Response: \n{response.text}')
        completed_successfully = True
        break

# Check if we reached maximum iterations without completing
if not completed_successfully:
    print(f"\nError: Reached maximum iterations without a final response.")
    print("The agent may be stuck in a loop or the task may be too complex.")
    print("Consider simplifying your request or increasing the iteration limit.")
    sys.exit(1)