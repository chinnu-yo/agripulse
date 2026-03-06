import sys
import os
import unittest

# Adjust path to enable importing module directly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules.scoring_engine import calculate_suitability_score
from modules.constants import CROP_CONFIGS

class TestScoringEngine(unittest.TestCase):
    def test_case_1_perfect_soil(self):
        soil_data = {"nitrogen": 50, "phosphorus": 35, "potassium": 200, "ph_level": 6.5}
        crop_config = CROP_CONFIGS["TOMATO"]
        
        score, health, _ = calculate_suitability_score(soil_data, crop_config)
        self.assertEqual(score, 100.0)
        self.assertEqual(health, "Optimal")
        
    def test_case_2_single_deficiency(self):
        # 100 - 15 (N<20) - 10 (N<40) = 75.0
        soil_data = {"nitrogen": 18, "phosphorus": 35, "potassium": 200, "ph_level": 6.5}
        crop_config = CROP_CONFIGS["TOMATO"]
        
        score, health, _ = calculate_suitability_score(soil_data, crop_config)
        self.assertEqual(score, 75.0)
        self.assertEqual(health, "Deficient")

    def test_case_3_critical(self):
        # 100 - 20(pH) - 15(N) - 15(P) - 15(K) - 10(N<50) = 25.0
        soil_data = {"nitrogen": 10, "phosphorus": 8, "potassium": 100, "ph_level": 5.0}
        crop_config = CROP_CONFIGS["WHEAT"]
        
        score, health, penalties = calculate_suitability_score(soil_data, crop_config)
        self.assertEqual(score, 25.0)
        self.assertEqual(health, "Critical")
        
    def test_case_4_ph_issue_only(self):
        # 100 - 20(pH) = 80.0
        soil_data = {"nitrogen": 50, "phosphorus": 35, "potassium": 200, "ph_level": 8.5}
        crop_config = CROP_CONFIGS["RICE"]
        
        score, health, _ = calculate_suitability_score(soil_data, crop_config)
        self.assertEqual(score, 80.0)
        self.assertEqual(health, "Optimal")

if __name__ == '__main__':
    unittest.main()
