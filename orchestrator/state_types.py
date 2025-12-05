from typing_extensions import TypedDict
from typing import Optional, Any

class PatientState(TypedDict):
    """The state shared across all nodes."""
    input: str # The initial user message
    symptoms: Optional[list] # Output from conversational_node
    processed_features: Optional[list] # Missing step: Data processing features for ML model
    feature_dict: Optional[dict] # Missing step: Full data dict for treatment
    risk: Optional[float] # Output from diagnostic_node
    treatment: Optional[str] # Output from treatment_node
    
# NOTE: Add this import to your file!
# from .state_types import PatientState