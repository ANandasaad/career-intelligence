
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from schemas.resume import ResumeData
from models.llm import llm
from prompts.resume_parser import RESUME_PARSER_PROMPT
def build_resume_parser_chain():
    parser = PydanticOutputParser(pydantic_object=ResumeData)
    prompt = PromptTemplate(
        template=RESUME_PARSER_PROMPT,
        input_variables=["resume_text"],
        partial_variables={
            "format_instructions": parser.get_format_instructions()
        },
    )


    return prompt | llm | parser



def parse_resume_with_llm(raw_text: str) -> dict:
    chain = build_resume_parser_chain()
    result: ResumeData = chain.invoke({"resume_text": raw_text})
    return result.model_dump()