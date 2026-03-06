import os
import io
import sys
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

# Add local modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from modules import csv_parser, crop_config, scoring_engine, deficiency_detector, recommendation_engine, ai_integration, json_formatter

frontend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../frontend')
app = Flask(__name__, static_folder=frontend_dir, static_url_path='')

# Allow CORS for deployed frontend domain
origins = os.environ.get("ALLOWED_ORIGINS", "*")
CORS(app, resources={r"/api/*": {"origins": origins}})

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    if os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

@app.route('/api/analyze', methods=['POST'])
def analyze():
    try:
        # 1. Input Extraction
        if 'csv_file' not in request.files:
            return jsonify({"error": "Missing 'csv_file' field"}), 400
            
        file = request.files['csv_file']
        
        if 'target_crop' not in request.form:
            return jsonify({"error": "Missing 'target_crop' field"}), 400
            
        target_crop = request.form['target_crop'].upper()
        
        # 2. Process through modules
        # Convert file upload to stream
        try:
            file_stream = io.StringIO(file.read().decode('utf-8'))
        except UnicodeDecodeError:
            return jsonify({"error": "File must be valid utf-8 CSV"}), 400
            
        soil_data = csv_parser.parse(file_stream)
        
        config = crop_config.get_config(target_crop)
        
        score, health, _ = scoring_engine.calculate_suitability_score(soil_data, config)
        
        deficiencies = deficiency_detector.detect(soil_data, crop_config=config)
        
        fertilizer_plan = recommendation_engine.generate(deficiencies, soil_data, config)
        
        ai_explanation = ai_integration.explain(soil_data, target_crop, deficiencies, fertilizer_plan)
        # 3. Format output explicitly matching hackathon strict JSON Schema
        result = json_formatter.format_response(
            soil_data['soil_id'],
            target_crop,
            health,
            deficiencies,
            fertilizer_plan,
            score,
            ai_explanation
        )
        
        return jsonify(result), 200
        
    except ValueError as ve:
        return jsonify({
            "error": "Validation Error",
            "details": str(ve)
        }), 400
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            "error": "Server Error",
            "details": "An unexpected server condition occurred during processing."
        }), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
