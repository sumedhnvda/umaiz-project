from .database import SessionLocal
from .models.hcp import HCP
from .models.material import Material
from .models.sample import Sample

def seed_db():
    db = SessionLocal()
    try:
        # Check if we already have HCPs
        if db.query(HCP).count() == 0:
            hcps = [
                HCP(name="Dr. Smith", specialty="Oncology", institution="City Hospital"),
                HCP(name="Dr. Sharma", specialty="Cardiology", institution="Northside Clinic"),
                HCP(name="Dr. Jones", specialty="Neurology", institution="Westend Hospital")
            ]
            db.add_all(hcps)
            
        if db.query(Material).count() == 0:
            materials = [
                Material(name="OncoBoost Phase III Data", type="Brochure"),
                Material(name="CardioSafe Overview", type="PDF"),
                Material(name="NeuroPlus Clinical Trial", type="Video")
            ]
            db.add_all(materials)
            
        if db.query(Sample).count() == 0:
            samples = [
                Sample(name="OncoBoost Starter Kit", sku="OB-100"),
                Sample(name="CardioSafe 10mg", sku="CS-010"),
                Sample(name="NeuroPlus 50mg", sku="NP-050")
            ]
            db.add_all(samples)
            
        db.commit()
    finally:
        db.close()
