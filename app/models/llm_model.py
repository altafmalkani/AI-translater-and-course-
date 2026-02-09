from langchain.agents import create_agent
# from langchain_openai import ChatOpenAI
from langchain_cerebras import ChatCerebras
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("CEREBRAS_API_KEY")
# base_url = os.getenv("CEREBRAS_BASE_URL")

model = ChatCerebras(
    model="zai-glm-4.7",
    api_key=api_key,
)

def get_llm_response(prompt):

    result = model.invoke(prompt)

    return result.content