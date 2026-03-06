import os
import requests
import json
import sys

# Ensure constants are reachable
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.constants import UNIVERSAL_THRESHOLDS, CROP_CONFIGS

def explain(soil_data, target_crop, deficiencies, fertilizer_plan):
    """
    Calls Gemini API to generate a farmer-friendly explanation.
    Includes a 5-second timeout and fallback mechanism.
    """
    system_prompt = "You are an agricultural advisor explaining soil test results to a small-scale farmer with limited technical knowledge. Use simple language (6th-grade reading level), avoid jargon, and focus on practical biology—WHY the plant needs each nutrient and WHAT happens without it. Be encouraging and actionable."
    
    n_val = soil_data['nitrogen']
    p_val = soil_data['phosphorus']
    k_val = soil_data['potassium']
    ph_val = soil_data['ph_level']
    
    config = CROP_CONFIGS.get(target_crop, {})
    ideal_ph_range = f"{config.get('ideal_ph_min', 6.0)}-{config.get('ideal_ph_max', 7.0)}"
    
    threshold_n = config.get('high_demand_threshold') if config.get('key_nutrient') == 'nitrogen' else UNIVERSAL_THRESHOLDS['nitrogen']
    threshold_p = config.get('high_demand_threshold') if config.get('key_nutrient') == 'phosphorus' else UNIVERSAL_THRESHOLDS['phosphorus']
    threshold_k = config.get('high_demand_threshold') if config.get('key_nutrient') == 'potassium' else UNIVERSAL_THRESHOLDS['potassium']
    
    user_prompt = f"""
The soil test shows:
- Target Crop: {target_crop}
- Nitrogen: {n_val} mg/kg (needs {threshold_n}+)
- Phosphorus: {p_val} mg/kg (needs {threshold_p}+)
- Potassium: {k_val} mg/kg (needs {threshold_k}+)
- pH: {ph_val} (ideal for {target_crop}: {ideal_ph_range})

Deficiencies: {', '.join(deficiencies) if deficiencies else 'None'}
Recommended fertilizers: {fertilizer_plan}

Instructions for your response:
1. Explain in 3-4 sentences why the {target_crop} crop needs these specific nutrients/fertilizers.
2. Use very simple plant biology (e.g. "Nitrogen helps the leaves grow green").
3. Mention the deficient nutrients by name and their role in plant growth.
4. If there are no deficiencies, praise the soil health.
"""
    
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("LLM_API_KEY")
    if not api_key:
        return _fallback_explanation(deficiencies, target_crop)

    combined_prompt = f"System Instruction: {system_prompt}\n\nUser Input: {user_prompt}"

    try:
        response = requests.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}",
            headers={"Content-Type": "application/json"},
            json={
                "contents": [
                    {
                        "parts": [{"text": combined_prompt}]
                    }
                ],
                "generationConfig": {
                    "temperature": 0.4,
                    "maxOutputTokens": 150
                }
            },
            timeout=5.0
        )
        print(response)
        if response.status_code == 200:
            data = response.json()
            return data["candidates"][0]["content"]["parts"][0]["text"].strip()
        else:
            return _fallback_explanation(deficiencies, target_crop)
            
    except Exception as e:
        import traceback
        traceback.print_exc()
        return _fallback_explanation(deficiencies, target_crop)

def _fallback_explanation(deficiencies, target_crop):
    if not deficiencies:
        return f"Your soil contains ideal nutrient levels for growing {target_crop}. Plants will be able to efficiently develop strong roots, stems, and yields."
    
    deficient_str = ", ".join(deficiencies)
    return f"Your soil currently lacks adequate levels of {deficient_str}. Because {target_crop} plants require these specific nutrients to perform vital biological functions like photosynthesis and root expansion, we recommend applying the suggested fertilizers to restore optimal soil balance."
