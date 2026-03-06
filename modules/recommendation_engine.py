def generate(deficiencies, soil_data, crop_config):
    """
    Generates actionable fertilizer plan text based on deficiencies.
    Fallback hardcoded rates:
    - N < 20 -> Urea (46-0-0) at 50 kg/ha
    - P < 15 -> DAP (18-46-0) at 30 kg/ha
    - K < 150 -> MOP (0-0-60) at 40 kg/ha
    - pH < ideal_min -> Lime
    - pH > ideal_max -> Sulfur
    """
    actions = []
    
    if 'nitrogen' in deficiencies:
        actions.append("Apply 50 kg/ha of urea (for nitrogen)")
        
    if 'phosphorus' in deficiencies:
        actions.append("Apply 30 kg/ha of DAP (for phosphorus)")
        
    if 'potassium' in deficiencies:
        actions.append("Apply 40 kg/ha of MOP (for potassium)")
        
    if 'ph_level' in deficiencies:
        ph = soil_data['ph_level']
        if ph < crop_config['ideal_ph_min']:
            actions.append("Apply Lime to raise pH")
        elif ph > crop_config['ideal_ph_max']:
            actions.append("Apply Sulfur to lower pH")
            
    if not actions:
        return "Optimal levels observed. Continue standard maintenance regime."
        
    if len(actions) == 1:
        plan = actions[0]
    else:
        plan = ", ".join(actions[:-1]) + " and " + actions[-1]
        
    return plan + ". Test soil again in 30 days."
