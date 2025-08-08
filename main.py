from dotenv import load_dotenv
import getpass
import os
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()
if not os.environ.get("GOOGLE_API_KEY"):
  os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter API key for Google Gemini: ")

model = init_chat_model("gemini-2.5-flash", model_provider="google-genai")

while True:
    x = input("Human: ")
    if x == 'END': break
    
    messages = [
        SystemMessage("Detect the language and translate it to English. Copy the tone and other properties of ways of speaking. Only output the translated end and nothing else."),
        HumanMessage(x),
    ]
    print('AI:\n', model.invoke(messages).content)
