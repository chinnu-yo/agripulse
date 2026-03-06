import pandas as pd
import io

def parse(file_stream):
    """
    Parses a CSV file stream into a dictionary representing a single soil sample row.
    Expects single row submissions from users, or reads the first valid row.
    """
    try:
        df = pd.read_csv(file_stream)
        
        # Verify required columns exist EXACTLY
        required_cols = ['soil_id', 'nitrogen', 'phosphorus', 'potassium', 'ph_level']
        missing = [col for col in required_cols if col not in df.columns]
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(missing)}")
        
        # Take the first record
        if df.empty:
            raise ValueError("CSV file is empty.")
            
        record = df.to_dict('records')[0]
        
        # Type and bounds validation
        n = float(record['nitrogen'])
        p = float(record['phosphorus'])
        k = float(record['potassium'])
        ph = float(record['ph_level'])
        
        if not (0 <= n <= 300):
            raise ValueError("Nitrogen must be between 0 and 300 mg/kg")
        if not (0 <= p <= 100):
            raise ValueError("Phosphorus must be between 0 and 100 mg/kg")
        if not (0 <= k <= 300):
            raise ValueError("Potassium must be between 0 and 100 mg/kg")
        if not (4.0 <= ph <= 9.0):
            raise ValueError("pH must be between 4.0 and 9.0")
            
        return {
            'soil_id': str(record['soil_id']),
            'nitrogen': n,
            'phosphorus': p,
            'potassium': k,
            'ph_level': ph
        }
    except pd.errors.EmptyDataError:
        raise ValueError("The provided CSV file is empty or malformed.")
    except Exception as e:
        raise ValueError(f"Invalid file format: {str(e)}")
