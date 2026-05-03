import argparse
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
	raise RuntimeError("API key is not found")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()

prompt = args.user_prompt

response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)

if response.usage_metadata is None:
	raise RuntimeError("An unexpected error accured.")

print(f"User prompt: {prompt}")
print(f"Prompt Tokens: {response.usage_metadata.prompt_token_count}")
print(f"Response Tokens: {response.usage_metadata.total_token_count}")
print("Response: ")
print(response.text)
