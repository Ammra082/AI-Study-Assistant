from langchain.tools import tool
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os

# Use a fast model for background tasks like summarizing
tool_llm = ChatGroq(
    model_name="llama-3.3-70b-versatile", 
    groq_api_key=os.getenv("GROQ_API_KEY")
)

@tool
def generate_flashcards(text: str) -> str:
    """
    Creates study flashcards (Question/Answer pairs) from the provided text.
    Use this when the user specifically asks for 'flashcards' or 'quiz'.
    """
    prompt = ChatPromptTemplate.from_template(
        "Based on this lecture content, create 5 flashcards. "
        "Format: Q: [Question] | A: [Answer]\n\nContent: {text}"
    )
    chain = prompt | tool_llm
    return chain.invoke({"text": text}).content

@tool
def summarize_text(text: str) -> str:
    """
    Generates a concise summary of the provided lecture notes.
    Use this when the user asks to 'summarize', 'simplify', or 'explain briefly'.
    """
    prompt = ChatPromptTemplate.from_template(
        "Summarize the following notes into a few bullet points of key takeaways:\n\n{text}"
    )
    chain = prompt | tool_llm
    return chain.invoke({"text": text}).content