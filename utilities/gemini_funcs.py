from google import genai 
from consts import GEMINI_MODEL
def initialize_client(api_key): 
    return genai.Client(api_key=api_key) 

def get_response(client,model=GEMINI_MODEL,contents=None): 
    if not contents: 
        print('no contents provided to get a response')
        return False 
    return client.models.generate_content(
        model=model,
        contents=contents)
def get_response_and_get_json_object(client,model=GEMINI_MODEL,contents=None):
    response = get_response(client,model,contents)
    response_json = { 
        "prompt":contents,
        "response" : response.text, 
        "model" : model,
        "tokens" : response.usage_metadata.total_token_count
    }
    return response_json