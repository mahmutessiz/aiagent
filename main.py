import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from system_prompt import system_prompt
from get_files_info import available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client  = genai.Client(api_key=api_key) 


def main():
   
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    # Calling the generate_content method
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions] ,system_instruction=system_prompt)
        )

    if response.usage_metadata is None:
        raise RuntimeError("API request failed: usage_metadata is missing from the response.")

    # 2. Extract metadata
    usage = response.usage_metadata

    # 3. Print token counts in the exact format required
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {usage.prompt_token_count}")
        print(f"Response tokens: {usage.candidates_token_count}")   
    # 4. Print the actual text
    print("Response:")
    
    if response.function_calls:
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")


if __name__ == "__main__":
    main()
