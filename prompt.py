from langchain_core.prompts import PromptTemplate 

_template_prompt = """Please provide a concise summary of the following text in 2-3 sentences. 
Focus on the main ideas and key points.

Text: {text}

Summary:"""

summary_prompt = PromptTemplate(
    input_variables=["text"],
    template=_template_prompt
)