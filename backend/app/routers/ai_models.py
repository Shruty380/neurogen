from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.ai.biomarker_model import biomarker_classifier
from fastapi import HTTPException

router = APIRouter(prefix="/ai", tags=["AI Models"])

from pydantic import BaseModel, Field

class BiomarkerInput(BaseModel):
    amyloid_beta_42: Optional[float] = Field(1200.0, ge=0, le=5000)
    phospho_tau_181: Optional[float] = Field(180.0, ge=0, le=2000)
    neurofilament_light: Optional[float] = Field(1500.0, ge=0, le=10000)
    alpha_synuclein: Optional[float] = Field(1200.0, ge=0, le=10000)
    dopamine_transporter: Optional[float] = Field(70.0, ge=0, le=200)
    sod1_activity: Optional[float] = Field(85.0, ge=0, le=200)
    huntingtin_mutant: Optional[float] = Field(50.0, ge=0, le=500)
    glial_fibrillary_acidic_protein: Optional[float] = Field(150.0, ge=0, le=1000)
    brain_derived_neurotrophic_factor: Optional[float] = Field(18.0, ge=0, le=100)
    inflammatory_index: Optional[float] = Field(4.0, ge=0, le=50)

@router.post("/predict/disease")
def predict_disease(biomarkers: BiomarkerInput):
    """
    Predict neurodegenerative disease from biomarker levels.
    Uses a Random Forest classifier trained on synthetic biological data.
    """
    try:
        biomarker_dict = biomarkers.model_dump()
        result = biomarker_classifier.predict(biomarker_dict)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@router.get("/demo/alzheimers")
def demo_alzheimers_prediction():
    """Demo prediction using typical Alzheimer's biomarker profile"""
    alzheimers_profile = {
        "amyloid_beta_42": 450.0,
        "phospho_tau_181": 420.0,
        "neurofilament_light": 1900.0,
        "alpha_synuclein": 1150.0,
        "dopamine_transporter": 72.0,
        "sod1_activity": 88.0,
        "huntingtin_mutant": 48.0,
        "glial_fibrillary_acidic_protein": 210.0,
        "brain_derived_neurotrophic_factor": 13.0,
        "inflammatory_index": 7.5
    }
    result = biomarker_classifier.predict(alzheimers_profile)
    result["demo_profile"] = "Typical Alzheimer's Disease biomarker pattern"
    return result

@router.get("/demo/parkinsons")
def demo_parkinsons_prediction():
    """Demo prediction using typical Parkinson's biomarker profile"""
    parkinsons_profile = {
        "amyloid_beta_42": 1250.0,
        "phospho_tau_181": 175.0,
        "neurofilament_light": 1450.0,
        "alpha_synuclein": 2900.0,
        "dopamine_transporter": 32.0,
        "sod1_activity": 92.0,
        "huntingtin_mutant": 44.0,
        "glial_fibrillary_acidic_protein": 155.0,
        "brain_derived_neurotrophic_factor": 19.0,
        "inflammatory_index": 5.2
    }
    result = biomarker_classifier.predict(parkinsons_profile)
    result["demo_profile"] = "Typical Parkinson's Disease biomarker pattern"
    return result

@router.get("/model/info")
def get_model_info():
    """Get information about the AI model"""
    return {
        "model_type": "Random Forest Classifier",
        "algorithm": "Ensemble of 100 decision trees",
        "features": biomarker_classifier.feature_names,
        "diseases_classified": biomarker_classifier.disease_labels,
        "training_samples": 1000,
        "model_accuracy_percent": round(biomarker_classifier.accuracy * 100, 1),
        "explainable_ai": True,
        "feature_importance_available": True,
        "biological_context": "Model trained on synthetic data following known biomarker patterns for each disease",
        "real_world_equivalent": "Models like this are trained on ADNI, PPMI, and other clinical biomarker databases"
    }