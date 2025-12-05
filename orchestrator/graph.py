from langgraph.graph import StateGraph, END, START
import requests
from state_types import PatientState # Ensure this is the class defining your state

def data_processing_node(state):
    # Retrieve current data
    symptoms = state.get("symptoms", [])
    patient_id = state.get("patient_id", "default_id") # Assume ID is set elsewhere or retrieved

    # 1. Simulate feature mapping (Symptoms -> ML features)
    # In a real system, you'd map text symptoms to binary/count features.
    
    # 2. Simulate retrieving features needed by BOTH ML and Treatment
    # The ML model needs a list/array of numerical features (processed_features)
    # The Treatment API might need a structured dictionary (feature_dict)
    
    # DUMMY PROCESSING:
    processed_features = [1.0, 0.5, len(symptoms)] # Numerical features for XGBoost
    feature_dict = {
        "symptoms": symptoms, 
        "vitals": 98.6, # Example from a real lookup
        "risk_factors": ["smoking"]
    }
    
    state["processed_features"] = processed_features
    state["feature_dict"] = feature_dict # Used by treatment_node
    return state

def conversational_node(state):
    res = requests.post("http://conversational:8001/extract", json={"message": state["input"]})
    state["symptoms"] = res.json()["symptoms"]
    return state

def diagnostic_node(state):
    features = state["processed_features"]
    res = requests.post("http://diagnostic:8002/predict", json={"data": features})
    state["risk"] = res.json()["risk_score"]
    return state

def treatment_node(state):
    res = requests.post("http://treatment:8003/recommend",
                        json=state["feature_dict"])
    state["treatment"] = res.json()["treatment"]
    return state



graph = StateGraph(PatientState)

graph.add_node("conversation", conversational_node)
graph.add_node("data_process", data_processing_node) # NEW NODE
graph.add_node("diagnostic", diagnostic_node)
graph.add_node("treatment", treatment_node)

# NEW EDGES
graph.add_edge(START, "conversation")
graph.add_edge("conversation", "data_process") # Conversation leads to Data Processing
graph.add_edge("data_process", "diagnostic")   # Data Processing feeds the Diagnostic model
graph.add_edge("diagnostic", "treatment")
graph.add_edge("treatment", END)



workflow = graph.compile()
