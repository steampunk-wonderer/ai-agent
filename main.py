import os 
from dotenv import load_dotenv
from consts import GEMINI_API_KEY_NAME , GEMINI_MODEL , SINGLE_JSON_PATH,SYSTEM_PROMPT
import sys
from utilities.file_functions import * 
from utilities.gemini_funcs import *
from google import genai
import argparse
from google.genai import types
from functions.get_files_info import * 
from functions.get_file_content import *
from functions.write_file import *
from functions.run_python_file import run_python_file
from call_function import available_functions,call_function

'''
def main():
    load_dotenv()
    api_key = os.environ.get(GEMINI_API_KEY_NAME)
    if not api_key: 
        raise RuntimeError("the api key wasnt found ! ")
    client = initialize_client(api_key)
    test_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    # response_object = get_response_and_get_json_object(client=client,contents=test_prompt,)
    # write_data_to_json(data=response_object)
    # append_json_data_to_file(data=response_object)
    response = get_response(client=client, contents= test_prompt)
    print(response.text)
'''


def main():

    # print("get_files_info",get_files_info)
    # get_files_info(".")
    # print('get file content : ',get_file_content)
    # get_file_content('./calculator','main.py')
    # get_files_info('./calculator','.')
    # write_file('calculator','test/whatever.py','')
    # run_python_file('calculator','my_test.py')
    # sys.exit()

    #argparser 
    parser = argparse.ArgumentParser(description="chatbot")
    parser.add_argument('user_input',type=str,help="add the user input here")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Load environment variables from .env
    load_dotenv()
    # Read API key
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError(
            "GEMINI_API_KEY was not found. Make sure it exists in your .env file."
        )
    # Create Gemini client
    client = genai.Client(api_key=api_key)
    # Required prompt (exact string for tests)
    if args.user_input : 
        prompt = args.user_input 
    else : 
        prompt = (
            "Why is Boot.dev such a great place to learn backend development? "
            "Use one paragraph maximum."
        )
    if args.verbose:
        print(f"User prompt: {prompt}")

    #pass messages list as the prompt 
    messages = [types.Content(
                role="user", 
                parts=[types.Part(text=prompt)])
            ]
    

    for _ in range(20): 
        #------------------------------------------------------------#
        # Generate response
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0,tools=[available_functions]),
        ) #temperature 0 = deterministic
        #------------------------------------------------------------#
        # ✅ 1) Append model candidates to history (MISSING in your code)   
        #with easch response basically the ai returns a condidate or some of them . This is a text more or less for the ai that describes why it needs what it needs . So for example if the ai says i needs to call these 5 functions it also gives a candidate that says why does it want to do that or something like that . Without that it would just see the function resulsts in the messages without that explanation text that it needs 
        if not response.candidates:
            raise RuntimeError("No candidates returned from model.")
        for cand in response.candidates:
            if cand.content is not None:
                messages.append(cand.content)
        #------------------------------------------------------------#
        if not response.usage_metadata: 
            raise RuntimeError("metadata are empty . API ISSUE ? ")
        prompt_tokens = response.usage_metadata.prompt_token_count 
        response_tokens = response.usage_metadata
        if args.verbose:   
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {response_tokens}")
        #------------------------------------------------------------#
        # Print model output
        response_function_calls = response.function_calls
        if response_function_calls: 
            function_results = []
            for item in response_function_calls: 
                # print(f"Calling function: {item.name}({item.args})")
                function_call_result = call_function(item,verbose=args.verbose)
                if not function_call_result.parts  : 
                    raise Exception()
                if function_call_result.parts[0].function_response == None: 
                    raise Exception()
                if function_call_result.parts[0].function_response.response == None :
                    raise Exception()
                function_results.append(function_call_result.parts[0])
                if args.verbose : 
                    print(f"-> {function_call_result.parts[0].function_response.response}")  
            # ✅ 2) Feed tool outputs back to the model (THIS was missing)
            messages.append(types.Content(role="user", parts=function_results))
        else: 
            print('Response:')
            print(response.text)
            break
    else: 
        print("Error: reached max iterations (20) without a final response.")
        raise SystemExit(1)
    sys.exit()












if __name__ == "__main__":
    main()
