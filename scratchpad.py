from langchain_core.prompts import PromptTemplate

tempate = PromptTemplate.from_template("Write an essay on {topic}.")

print(tempate.format(topic="nationalism"))
print(tempate.format(topic="my school"))
print(tempate("polution"))