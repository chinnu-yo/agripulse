UNIVERSAL_THRESHOLDS = {
    "nitrogen": 20.0,
    "phosphorus": 15.0,
    "potassium": 150.0
}

CROP_CONFIGS = {
    "TOMATO": {
        "ideal_ph_min": 6.0,
        "ideal_ph_max": 7.0,
        "key_nutrient": "nitrogen",
        "high_demand_threshold": 40.0
    },
    "WHEAT": {
        "ideal_ph_min": 6.0,
        "ideal_ph_max": 7.5,
        "key_nutrient": "nitrogen",
        "high_demand_threshold": 50.0
    },
    "RICE": {
        "ideal_ph_min": 5.5,
        "ideal_ph_max": 7.0,
        "key_nutrient": "nitrogen",
        "high_demand_threshold": 35.0
    },
    "MAIZE": {
        "ideal_ph_min": 5.8,
        "ideal_ph_max": 7.0,
        "key_nutrient": "phosphorus",
        "high_demand_threshold": 30.0
    }
}
