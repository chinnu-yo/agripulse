def detect(soil_data, universal_thresholds=None, crop_config=None):
    if universal_thresholds is None:
        universal_thresholds = {"nitrogen": 20.0, "phosphorus": 15.0, "potassium": 150.0}
        
    deficiencies = []
    
    if soil_data['nitrogen'] < universal_thresholds['nitrogen']:
        deficiencies.append('nitrogen')
    
    if soil_data['phosphorus'] < universal_thresholds['phosphorus']:
        deficiencies.append('phosphorus')
        
    if soil_data['potassium'] < universal_thresholds['potassium']:
        deficiencies.append('potassium')
        
    if crop_config:
        if soil_data['ph_level'] < crop_config['ideal_ph_min'] or \
           soil_data['ph_level'] > crop_config['ideal_ph_max']:
            if 'ph_level' not in deficiencies:
                deficiencies.append('ph_level')
                
    return deficiencies
