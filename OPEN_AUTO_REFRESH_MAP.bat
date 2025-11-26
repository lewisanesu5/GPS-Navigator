@echo off
REM Auto-Refresh Live Map Launcher
REM Opens the auto-refresh wrapper

cd /d "%~dp0"

python -c "
from pathlib import Path
import webbrowser

# Create the auto-refresh wrapper
wrapper_html = '''<!DOCTYPE html>
<html>
<head>
    <meta charset=\"UTF-8\">
    <title>Navigator - Live Map</title>
    <meta http-equiv=\"refresh\" content=\"2\">
    <style>
        body { 
            margin: 0; padding: 0; 
            font-family: Arial, sans-serif; 
            background: #f5f5f5;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            text-align: center;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .header h1 { margin: 0; font-size: 24px; }
        .status { margin-top: 10px; font-size: 14px; }
        .dot { 
            display: inline-block; 
            width: 8px; 
            height: 8px; 
            background: #4CAF50; 
            border-radius: 50%; 
            animation: pulse 1s infinite;
            margin-right: 8px;
        }
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        .instructions {
            background: white;
            margin: 20px;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        .code {
            background: #f0f0f0;
            padding: 12px;
            border-radius: 4px;
            font-family: monospace;
            margin: 10px 0;
            border-left: 3px solid #667eea;
        }
        .map-container {
            margin: 20px;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        #map-frame {
            width: 100%;
            height: 600px;
            border: none;
        }
    </style>
</head>
<body>
    <div class=\"header\">
        <h1>Navigator - Live Map</h1>
        <div class=\"status\">
            <span class=\"dot\"></span>
            Auto-Refreshing Every 2 Seconds
        </div>
    </div>

    <div class=\"instructions\">
        <h2>How to Use</h2>
        <p><strong>Step 1:</strong> This page auto-refreshes every 2 seconds</p>
        <p><strong>Step 2:</strong> Open another terminal and run:</p>
        <div class=\"code\">python main.py --mode live --no-prompt --source Pune --destination Mumbai</div>
        <p><strong>Step 3:</strong> Change the route and watch the map update automatically!</p>
        <p>Example commands:</p>
        <div class=\"code\">python main.py --mode live --no-prompt --source Surat --destination Nagpur</div>
        <div class=\"code\">python main.py --mode live --no-prompt --source Bangalore --destination Chennai</div>
    </div>

    <div class=\"map-container\">
        <iframe id=\"map-frame\" src=\"live_route_map.html\"></iframe>
    </div>

    <script>
        // Cache-bust the iframe every time the page refreshes
        window.addEventListener('load', function() {
            var iframe = document.getElementById('map-frame');
            var timestamp = Date.now();
            iframe.src = 'live_route_map.html?t=' + timestamp;
        });
    </script>
</body>
</html>
'''

# Save the wrapper
wrapper_path = Path('auto_refresh_live_map.html')
with open(wrapper_path, 'w', encoding='utf-8') as f:
    f.write(wrapper_html)

print(f'[OK] Created auto-refresh wrapper')

# Open in browser
import webbrowser
webbrowser.open(f'file:///{wrapper_path.absolute()}')
print(f'[+] Browser opening...')
print(f'')
print(f'Now open PowerShell and run:')
print(f'  python main.py --mode live --no-prompt --source Pune --destination Mumbai')
print(f'')
print(f'The map will update automatically as you run new commands!')
"

pause
