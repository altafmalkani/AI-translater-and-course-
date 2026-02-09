from app.models.llm_model import get_llm_response
from langchain_core.prompts import PromptTemplate


def summarizer(content):
    with open("./app/prompts/summarization_prompt.txt", "r", encoding="utf-8") as file:
        summary_prompt = file.read()
        template = PromptTemplate.from_template(summary_prompt)
        prompt = template.format(content=content)

        return get_llm_response(prompt)