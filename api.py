import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# 🔑 Teri API Key
VALID_KEY = "demo"

# Original API details
ORIGINAL_API_URL = "https://aadhaar.asurpapa.workers.dev/api"
ORIGINAL_KEY = "1"

@app.route('/')
def home():
    return jsonify({
        "status": True,
        "message": "Aadhaar Info API is working! (X-TRACE Edition)",
        "developer": "@x_TRACEOWNER",
        "credit": "@x_TRACEOWNER",
        "endpoints": {
            "info": "/api?key=YOUR_KEY&aadhaar=AADHAAR_NUMBER"
        },
        "example": "/api?key=demo&aadhaar=123412341234"
    })

@app.route('/api')
def aadhaar_info():
    # Get parameters
    key = request.args.get('key')
    aadhaar = request.args.get('aadhaar')
    
    # 🔐 Key verify
    if not key:
        return jsonify({
            "status": False,
            "error": "Missing API Key!",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 400
        
    if key != VALID_KEY:
        return jsonify({
            "status": False,
            "error": "Invalid API Key!",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 401
    
    if not aadhaar:
        return jsonify({
            "status": False,
            "error": "Missing 'aadhaar' parameter!",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 400
    
    # Validate Aadhaar (12 digits)
    if not aadhaar.isdigit() or len(aadhaar) != 12:
        return jsonify({
            "status": False,
            "error": "Invalid Aadhaar! Must be 12 digits.",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 400
    
    # Forward to original API
    params = {
        'key': ORIGINAL_KEY,
        'aadhaar': aadhaar
    }
    
    try:
        response = requests.get(ORIGINAL_API_URL, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        # 🔥 Clean response
        if isinstance(data, dict):
            # Remove original developer
            data.pop('developer', None)
            
            # Check if data exists
            if not data.get('response') or not data['response'].get('data'):
                return jsonify({
                    "status": False,
                    "message": "No data found",
                    "developer": "@x_TRACEOWNER",
                    "credit": "@x_TRACEOWNER"
                }), 404
            
            # Add branding
            data['developer'] = '@x_TRACEOWNER'
            data['credit'] = '@x_TRACEOWNER'
            
        return jsonify(data)
        
    except requests.exceptions.Timeout:
        return jsonify({
            "status": False,
            "error": "Server is busy! Please try again after some time.",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 504
        
    except requests.exceptions.ConnectionError:
        return jsonify({
            "status": False,
            "error": "Network issue! Please check your connection.",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 503
        
    except requests.exceptions.RequestException as e:
        return jsonify({
            "status": False,
            "error": "Service temporarily unavailable. Please try again later.",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 500
        
    except Exception as e:
        return jsonify({
            "status": False,
            "error": "Something went wrong. Please try again later.",
            "developer": "@x_TRACEOWNER",
            "credit": "@x_TRACEOWNER"
        }), 500

@app.route('/api/<path:path>')
def catch_all(path):
    return jsonify({
        "status": False,
        "error": "Invalid endpoint. Use /api?key=YOUR_KEY&aadhaar=AADHAAR_NUMBER",
        "developer": "@x_TRACEOWNER",
        "credit": "@x_TRACEOWNER"
    }), 404

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "status": False,
        "message": "No data found",
        "developer": "@x_TRACEOWNER",
        "credit": "@x_TRACEOWNER"
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "status": False,
        "message": "No data found",
        "developer": "@x_TRACEOWNER",
        "credit": "@x_TRACEOWNER"
    }), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))