def calculate_suitability_score(soil_data, crop_config):
    score = 100.0
    penalties = []
    
    # pH Penalty: -20 if outside range
    if soil_data['ph_level'] < crop_config['ideal_ph_min'] or \
       soil_data['ph_level'] > crop_config['ideal_ph_max']:
        score -= 20.0
        penalties.append('pH_out_of_range')
    
    # Standard Deficiencies: -15 each
    if soil_data['nitrogen'] < 20.0:
        score -= 15.0
        penalties.append('nitrogen_deficient')
    if soil_data['phosphorus'] < 15.0:
        score -= 15.0
        penalties.append('phosphorus_deficient')
    if soil_data['potassium'] < 150.0:
        score -= 15.0
        penalties.append('potassium_deficient')
    
    # Critical Crop Penalty: -10 additional
    key_nutrient = crop_config['key_nutrient']
    if soil_data[key_nutrient] < crop_config['high_demand_threshold']:
        score -= 10.0
        penalties.append('critical_crop_penalty')
    
    # Floor at 0
    score = max(0.0, score)
    
    # Classify health
    if score >= 80.0:
        health = "Optimal"
    elif score >= 50.0:
        health = "Deficient"
    else:
        health = "Critical"
    
    return score, health, penalties
