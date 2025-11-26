#!/usr/bin/env python
"""
Web Frontend for Navigator
A Flask-based interactive web UI for route planning
"""

from flask import Flask, render_template, request, jsonify, send_file
from pathlib import Path
import subprocess
import sys
import json
import os
import socket
import webbrowser
from threading import Timer
import datetime

app = Flask(__name__)
WORK_DIR = Path(__file__).parent

# Load available cities
def get_available_cities():
    """Get list of available cities."""
    try:
        if (WORK_DIR / "locations.json").exists():
            with open(WORK_DIR / "locations.json") as f:
                locs = json.load(f)
                return sorted(locs.keys())
    except:
        pass
    
    # Default cities
    return [
        "Aurangabad", "Bengaluru", "Bhopal", "Chennai", 
        "Hyderabad", "Indore", "Jaipur", "Mumbai", 
        "Nagpur", "Nashik", "Pune", "Surat"
    ]


@app.route('/')
def index():
    """Render main page."""
    cities = get_available_cities()
    return render_template('navigator.html', cities=cities)


@app.route('/api/weather')
def api_weather():
    """Get weather information for a city."""
    city = request.args.get('city', '')
    # Mock weather data (can be replaced with real API)
    weather_data = {
        'temperature': 28,
        'condition': 'Clear',
        'humidity': 60,
        'visibility': 10,
        'wind_speed': 5
    }
    return jsonify(weather_data)

@app.route('/api/traffic')
def api_traffic():
    """Get traffic information for a route."""
    source = request.args.get('source', '')
    destination = request.args.get('destination', '')
    import random
    traffic_status = {
        'status': ['light', 'moderate', 'heavy'][random.randint(0, 2)],
        'delay': random.randint(5, 60),
        'congestion': random.randint(10, 90)
    }
    return jsonify(traffic_status)

@app.route('/api/fuel-prices')
def api_fuel_prices():
    """Get current fuel prices."""
    fuel_prices = {
        'petrol': 100.50,
        'diesel': 95.20,
        'lpg': 65.00,
        'last_updated': str(datetime.datetime.now())
    }
    return jsonify(fuel_prices)

@app.route('/api/tolls')
def api_tolls():
    """Get toll information for a route."""
    distance = float(request.args.get('distance', 0))
    # Calculate toll (simplified)
    toll = max(0, (distance - 100) * 2) if distance > 100 else 0
    return jsonify({'estimated_toll': round(toll, 2)})

@app.route('/manifest.json')
def manifest():
    """Serve PWA manifest."""
    return send_file(WORK_DIR / 'manifest.json', mimetype='application/json')

@app.route('/service-worker.js')
def service_worker():
    """Serve service worker script."""
    return send_file(WORK_DIR / 'service-worker.js', mimetype='application/javascript')


@app.route('/api/route', methods=['POST'])
def api_route():
    """Calculate route between two cities with transport mode."""
    data = request.json
    source = data.get('source', '').strip()
    destination = data.get('destination', '').strip()
    via = data.get('via', '').strip()
    transport_mode = data.get('transport_mode', 'road').strip().lower()
    
    if not source or not destination:
        return jsonify({'error': 'Source and destination required'}), 400
    
    try:
        # Build command
        cmd = [
            sys.executable, 'main.py',
            '--mode', 'live',
            '--no-prompt',
            '--no-plot',
            '--source', source,
            '--destination', destination
        ]
        
        if via:
            cmd.extend(['--via', via])
        
        # Run navigator
        result = subprocess.run(
            cmd,
            cwd=str(WORK_DIR),
            capture_output=True,
            text=True,
            timeout=60
        )
        
        output = result.stdout + result.stderr
        
        # Extract distance, time, and path
        distance = None
        time_est = None
        path = []
        
        for line in output.split('\n'):
            if 'Distance:' in line and 'km' in line:
                try:
                    distance = float(line.split('Distance:')[1].split('km')[0].strip())
                except:
                    pass
            if 'ETA:' in line and 'min' in line:
                try:
                    time_est = float(line.split('ETA:')[1].split('min')[0].strip())
                except:
                    pass
            if 'Shortest path:' in line or 'path:' in line.lower():
                try:
                    path_str = line.split(':', 1)[1].strip()
                    # Handle both '→' and '->' separators
                    if '→' in path_str:
                        path = [city.strip() for city in path_str.split('→')]
                    elif '->' in path_str:
                        path = [city.strip() for city in path_str.split('->')]
                    else:
                        path = [city.strip() for city in path_str.split(',')]
                except:
                    pass
        
        # Adjust distance and time based on transport mode
        adjusted_distance = distance
        adjusted_time = time_est
        
        if transport_mode == 'air':
            # Air travel: 70% distance, significantly faster
            adjusted_distance = distance * 0.7 if distance else None
            adjusted_time = (time_est * 0.3) if time_est else None
        elif transport_mode == 'train':
            # Train: similar distance, slower than car
            adjusted_distance = distance * 1.05 if distance else None
            adjusted_time = (time_est * 1.4) if time_est else None
        elif transport_mode == 'bike':
            # Bike: same distance, much slower
            adjusted_distance = distance
            adjusted_time = (time_est * 3.5) if time_est else None
        # road is default, no adjustment
        
        return jsonify({
            'success': True,
            'source': source,
            'destination': destination,
            'distance': adjusted_distance,
            'time': adjusted_time,
            'path': path if path else [source, destination],
            'transport_mode': transport_mode,
            'message': f'Route calculated successfully via {transport_mode.upper()}! Map updated.'
        })
    
    except subprocess.TimeoutExpired:
        return jsonify({'error': 'Route calculation timeout'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/map')
def api_map():
    """Return path to current map file."""
    map_file = WORK_DIR / "live_route_map.html"
    if map_file.exists():
        return jsonify({'map_url': f'/map?t={os.path.getmtime(map_file)}'})
    return jsonify({'map_url': None})


@app.route('/map')
def map_view():
    """Serve the live route map."""
    map_file = WORK_DIR / "live_route_map.html"
    if map_file.exists():
        with open(map_file) as f:
            return f.read()
    return "<h1>No map generated yet. Calculate a route first!</h1>"


@app.route('/api/graph')
def api_graph():
    """Generate and return graph visualization."""
    source = request.args.get('source', '').strip()
    destination = request.args.get('destination', '').strip()
    
    if not source or not destination:
        return jsonify({'success': False, 'message': 'Source and destination required'}), 400
    
    try:
        # Run navigator with graph output
        cmd = [
            sys.executable, 'main.py',
            '--mode', 'live',
            '--no-prompt',
            '--plot',
            '--source', source,
            '--destination', destination
        ]
        
        result = subprocess.run(
            cmd,
            cwd=str(WORK_DIR),
            capture_output=True,
            text=True,
            timeout=60
        )
        
        output = result.stdout + result.stderr
        
        # Parse distance and path from output
        total_distance = None
        path = []
        
        for line in output.split('\n'):
            if 'Shortest path:' in line.lower() or 'path:' in line.lower():
                try:
                    # Extract path cities - handle multiple separators
                    path_str = line.split(':', 1)[1].strip()
                    if '→' in path_str:
                        path = [city.strip() for city in path_str.split('→')]
                    elif '->' in path_str:
                        path = [city.strip() for city in path_str.split('->')]
                    else:
                        path = [city.strip() for city in path_str.split(',')]
                except:
                    pass
            elif 'Distance:' in line and 'km' in line:
                try:
                    total_distance = float(line.split('Distance:')[1].split('km')[0].strip())
                except:
                    pass
        
        # Read the generated graph image
        graph_file = WORK_DIR / "route_graph.png"
        if graph_file.exists():
            import base64
            with open(graph_file, 'rb') as f:
                graph_data = base64.b64encode(f.read()).decode('utf-8')
            
            return jsonify({
                'success': True,
                'source': source,
                'destination': destination,
                'total_distance': total_distance or 0,
                'path': path,
                'graph_image': graph_data
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Graph generation failed - no image produced'
            }), 500
    
    except subprocess.TimeoutExpired:
        return jsonify({'success': False, 'message': 'Graph generation timeout'}), 500
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


if __name__ == '__main__':
    # Support Render deployment - use PORT environment variable if available
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_ENV', 'development') == 'development'
    
    # Get local IP address (for development mode only)
    if debug_mode:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
        except:
            local_ip = "localhost"
        
        print("\n" + "="*60)
        print("Lewis Navigator - Web Frontend")
        print("="*60)
        print("\n✓ Backend started successfully!")
        print(f"\n📱 Access from this device:")
        print(f"   → http://localhost:{port}")
        print(f"\n🌐 Access from another device on your network:")
        print(f"   → http://{local_ip}:{port}")
        print(f"\n📍 Local IP: {local_ip}")
        print(f"   (Make sure both devices are on the same network)")
        print("\n⏸️  Press Ctrl+C to stop the server\n")
        
        # Auto-open browser on localhost after a short delay
        def open_browser():
            webbrowser.open(f'http://localhost:{port}', new=2)
        
        timer = Timer(1.0, open_browser)
        timer.daemon = True
        timer.start()
    else:
        print(f"\n✓ Production server started on port {port}")
    
    # Run on all network interfaces (0.0.0.0) for Render/cloud deployment
    app.run(debug=debug_mode, host='0.0.0.0', port=port, use_reloader=False)
