from google import genai
from config import GEMINI_API_KEY, MODEL_NAME

client = genai.Client(api_key=GEMINI_API_KEY)

chat = client.chats.create(
    model=MODEL_NAME
)

print(dir(chat))