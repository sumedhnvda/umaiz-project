from langchain_core.tools import tool
from pydantic import BaseModel, Field
from ..llm import llm_context
from langchain_core.messages import SystemMessage, HumanMessage
import json

class SummarizeNotesInput(BaseModel):
    notes: str = Field(description="The raw notes or voice transcript to summarize.")

@tool(args_schema=SummarizeNotesInput)
def summarize_notes(notes: str) -> str:
    """Takes a longer raw note or voice-note transcript and returns a structured summary."""
    prompt = f"""Summarize the following notes into structured data. Extract:
1. topics_discussed
2. key_points (array of strings)
3. suggested_sentiment (positive, neutral, or negative)

Notes: {notes}

Output JSON format exactly like:
{{"topics_discussed": "...", "key_points": ["..."], "suggested_sentiment": "..."}}
"""
    response = llm_context.invoke([
        SystemMessage(content="You are a helpful assistant that extracts information into JSON format. Reply only with valid JSON."),
        HumanMessage(content=prompt)
    ])
    
    try:
        data = json.loads(response.content)
        return json.dumps(data)
    except json.JSONDecodeError:
        return response.content
