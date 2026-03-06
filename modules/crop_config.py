import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.constants import CROP_CONFIGS

def get_config(crop_name):
    """
    Returns the configuration dictionary for the specified crop name.
    Raises ValueError if the crop is not supported.
    """
    crop_upper = str(crop_name).upper()
    if crop_upper not in CROP_CONFIGS:
        raise ValueError(f"Unsupported crop type: '{crop_name}'. Supported crops are: {', '.join(CROP_CONFIGS.keys())}")
    return CROP_CONFIGS[crop_upper]
