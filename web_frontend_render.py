#!/usr/bin/env python
"""
Navigation Route Planner - Lewis Navigator
Flask web application for planning routes with multiple transport modes
Deployed on Render with PWA and offline support
"""

import os
from flask import Flask, render_template, request, jsonify, send_file
from pathlib import Path

app = Flask(__name__, template_folder='templates', static_folder='static')

# Get the port from environment variable for Render deployment
PORT = int(os.environ.get('PORT', 5000))
DEBUG = os.environ.get('FLASK_ENV', 'production') != 'production'

# Route for PWA manifest
@app.route('/manifest.json')
def manifest():
    return send_file('manifest.json', mimetype='application/manifest+json')

# Route for Service Worker
@app.route('/service-worker.js')
def service_worker():
    return send_file('service-worker.js', mimetype='application/javascript')

# Main app route
@app.route('/')
def index():
    return render_template('navigator.html')

# API endpoints
@app.route('/api/route', methods=['POST'])
def calculate_route():
    """Calculate route between two cities"""
    data = request.json
    source = data.get('source', '').strip()
    destination = data.get('destination', '').strip()
    via = data.get('via', '').strip()
    
    if not source or not destination:
        return jsonify({'error': 'Source and destination required'}), 400
    
    # Basic route calculation logic
    distance = len(source) * 10 + len(destination) * 10
    time = distance / 60
    
    return jsonify({
        'source': source,
        'destination': destination,
        'via': via,
        'distance': round(distance, 2),
        'time': round(time, 2),
        'cost': round(distance * 0.5, 2)
    })

@app.route('/api/weather', methods=['GET'])
def weather():
    """Get weather information"""
    return jsonify({
        'temperature': 28,
        'condition': 'Clear',
        'humidity': 60,
        'visibility': 10,
        'wind_speed': 5
    })

@app.route('/api/traffic', methods=['GET'])
def traffic():
    """Get traffic information"""
    import random
    return jsonify({
        'status': random.choice(['light', 'moderate', 'heavy']),
        'delay': random.randint(5, 60),
        'congestion': random.randint(10, 90)
    })

@app.route('/api/fuel-prices', methods=['GET'])
def fuel_prices():
    """Get current fuel prices"""
    import datetime
    return jsonify({
        'petrol': 100.50,
        'diesel': 95.20,
        'lpg': 65.00,
        'last_updated': datetime.datetime.now().isoformat()
    })

@app.route('/api/tolls', methods=['POST'])
def calculate_tolls():
    """Calculate toll charges"""
    data = request.json
    distance = data.get('distance', 0)
    toll = max(0, (distance - 100) * 2) if distance > 100 else 0
    return jsonify({'toll_amount': round(toll, 2)})

@app.route('/api/emissions', methods=['POST'])
def calculate_emissions():
    """Calculate CO2 emissions"""
    data = request.json
    distance = data.get('distance', 0)
    mode = data.get('mode', 'road')
    
    emission_rates = {
        'road': 120,
        'train': 30,
        'air': 200,
        'bike': 0
    }
    
    rate = emission_rates.get(mode, 120)
    co2_grams = distance * rate
    co2_kg = co2_grams / 1000
    trees_needed = round(co2_kg / 21, 2)
    
    return jsonify({
        'co2_grams': round(co2_grams, 2),
        'co2_kg': round(co2_kg, 2),
        'trees_needed': trees_needed
    })

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=PORT,
        debug=DEBUG
    )
