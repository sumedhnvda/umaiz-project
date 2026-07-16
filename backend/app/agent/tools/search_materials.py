from langchain_core.tools import tool
from ...database import SessionLocal
from ...models.material import Material
from ...models.sample import Sample

@tool
def search_materials(query: str) -> str:
    """Fuzzy-search materials/samples tables to match free-text mentions to catalog items. Returns both materials and samples."""
    db = SessionLocal()
    try:
        materials = db.query(Material).filter(Material.name.ilike(f"%{query}%")).all()
        samples = db.query(Sample).filter(Sample.name.ilike(f"%{query}%")).all()
        
        result = ""
        if materials:
            result += "Materials:\n" + "\n".join([f"- ID {m.id}: {m.name} ({m.type})" for m in materials]) + "\n"
        if samples:
            result += "Samples:\n" + "\n".join([f"- ID {s.id}: {s.name} (SKU: {s.sku})" for s in samples]) + "\n"
            
        if not result:
            return "No materials or samples found."
        return result
    finally:
        db.close()
