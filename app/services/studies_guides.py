from app.models.llm_model import get_llm_response
from langchain_core.prompts import PromptTemplate
def generate_study_guide(topic, subject, grade_level):
    prompt_template = (
        "Create a comprehensive study guide on the topic of '{topic}' "
        "for the subject of '{subject}' tailored to {grade_level} students. "
        "The study guide should include key concepts, important terms, "
        "and example questions to test understanding."
    )
    prompt = PromptTemplate.from_template(prompt_template).format(
        topic=topic,
        subject=subject,
        grade_level=grade_level
    )
    study_guide = get_llm_response(prompt)
    return study_guide