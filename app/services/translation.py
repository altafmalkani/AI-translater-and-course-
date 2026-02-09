from app.models.llm_model import get_llm_response
from langchain_core.prompts import PromptTemplate               
def translate_text(text, source_language, target_language):
    prompt_template = (
        "Translate the following text from {source_language} to {target_language}:\n\n"
        "{text}\n\n"
        "Translated text:"
    )
    prompt = PromptTemplate.from_template(prompt_template).format(
        source_language=source_language,
        target_language=target_language,
        text=text
    )
    translated_text = get_llm_response(prompt)
    return translated_text