def format_response(soil_id, target_crop, health, critical_deficiencies, fertilizer_plan, suitability_score, ai_explanation):
    """
    Formats the analysis result into the exact strict JSON schema defined for the hackathon.
    """
    return {
        "soil_id": soil_id,
        "target_crop": target_crop,
        "health_metrics": {
            "overall_health": health,
            "critical_deficiencies": critical_deficiencies
        },
        "recommendation": {
            "fertilizer_plan": fertilizer_plan,
            "suitability_score": float(suitability_score)
        },
        "ai_explanation": ai_explanation
    }
