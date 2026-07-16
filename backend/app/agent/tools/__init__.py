from .search_hcp import search_hcp
from .search_materials import search_materials
from .log_interaction import log_interaction
from .edit_interaction import edit_interaction
from .summarize_notes import summarize_notes
from .suggest_followups import suggest_followups

ALL_TOOLS = [
    search_hcp,
    search_materials,
    log_interaction,
    edit_interaction,
    summarize_notes,
    suggest_followups
]
