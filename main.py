import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from system_prompt import system_prompt
from get_files_info import available_functions
from functions.call_function import *


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client  = genai.Client(api_key=api_key) 


def main():
   
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    for _ in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions] ,system_instruction=system_prompt)
            )

        messages.append(response.candidates[0].content)

        if response.usage_metadata is None:
            raise RuntimeError("API request failed: usage_metadata is missing from the response.")

    
        usage = response.usage_metadata

    
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {usage.prompt_token_count}")
            print(f"Response tokens: {usage.candidates_token_count}")   
    
            print("Response:")
        

        function_results = []

        if response.function_calls:
                for function_call in response.function_calls:
                    
                    function_call_result = call_function(function_call, args.verbose)

                    if not function_call_result.parts:
                        raise Exception("Function call result has no parts")
            
                    first_part = function_call_result.parts[0]

                    if first_part.function_response is None:
                        raise Exception("Function response is missing")
            
                    if first_part.function_response.response is None:
                        raise Exception("Function response data is missing")

                    function_results.append(first_part)
                
                    if args.verbose:
                        print(f"-> {first_part.function_response.response}")
                    
                messages.append(types.Content(role="tool", parts=function_results))

        else:
            print(f"\nResponse: {response.text}")
            break
    else:
        print(f"\nERROR: Maximum iterations ({max_iterations}) reached without a final response.")
        print("The model might be stuck in a loop or the task is too complex.")
        sys.exit(1)


if __name__ == "__main__":
    main()
