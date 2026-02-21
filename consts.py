#AI BOT
GEMINI_API_KEY_NAME = "GEMINI_API_KEY"
GEMINI_MODEL = "gemini-2.5-flash" 
SYSTEM_PROMPT = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""
#PATHS 
SINGLE_JSON_PATH = "./data/single_json.json"
ALL_RESPONSES_JSON = "./data/all_responses.json"
#MAX_CHARS 
MAX_READ_CHARS = 10000
