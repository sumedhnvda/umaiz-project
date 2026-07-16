from langchain_groq import ChatGroq
from ..config import settings

llm_primary = ChatGroq(model=settings.GROQ_MODEL_PRIMARY, temperature=0.2, api_key=settings.GROQ_API_KEY)
llm_context = ChatGroq(model=settings.GROQ_MODEL_CONTEXT, temperature=0.2, api_key=settings.GROQ_API_KEY)
