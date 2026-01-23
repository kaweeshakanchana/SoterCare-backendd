import os
from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv


from ai_service import generate_ai_analysis

# 1. SETUP
load_dotenv()
app = Flask(__name__)
CORS(app)

# Dummy Data 
yesterday_data = {
    "date": "2026-01-17",
    "heart_rate_avg": 72,
    "falls_detected": 0,
    "urine_incontinence_count": 1,
    "mobility_score": 85
}

today_data = {
    "date": "2026-01-18",
    "heart_rate_avg": 105, 
    "falls_detected": 1,
    "urine_incontinence_count": 3,
    "mobility_score": 45
}

# 2. API ENDPOINT
@app.route('/sotercare-api', methods=['GET'])
def get_full_status():
    print(" Server: Request Received!")
    
  
    ai_summary_text = generate_ai_analysis(yesterday_data, today_data)

    return jsonify({
        "status": "success",
        "sensor_data": {
            "yesterday": yesterday_data,
            "today": today_data
        },
        "ai_report": ai_summary_text
    })

# 3. RUN SERVER
if __name__ == '__main__':
    print(" SoterCare Backend is Running on Port 5000...")
    app.run(host='0.0.0.0', port=5000, debug=True)