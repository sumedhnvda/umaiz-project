from langchain_core.tools import tool
from ...database import SessionLocal
from ...models.hcp import HCP

@tool
def search_hcp(query: str) -> str:
    """Fuzzy-search the HCPs table by name/specialty to resolve a doctor's name to an hcp_id."""
    db = SessionLocal()
    try:
        results = db.query(HCP).filter(HCP.name.ilike(f"%{query}%") | HCP.specialty.ilike(f"%{query}%")).all()
        if not results:
            return "No HCP found matching the query."
        
        return "Found HCPs:\n" + "\n".join([f"- ID {r.id}: {r.name}, {r.specialty} at {r.institution}" for r in results])
    finally:
        db.close()
