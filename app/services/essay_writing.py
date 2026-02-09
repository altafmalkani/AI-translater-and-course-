from app.models.llm_model import get_llm_response
from langchain_core.prompts import PromptTemplate

def write_essay(topic, level, length):
    with open("./app/prompts/essay_writing_prompt.txt", "r", encoding="utf-8") as file:
        essay_promtp = file.read()
        template = PromptTemplate.from_template(essay_promtp)
        prompt = template.format(topic=topic, level=level, length=length)
        result = get_llm_response(prompt)
        return result