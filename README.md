# Lewis Navigator 🗺️

**Engineered, Designed and Tested by Lewis**

A professional route planning system with both command-line and web-based interfaces. Find shortest paths using Dijkstra's algorithm and get real-world routes with turn-by-turn directions from OSRM.

## Features

- ✅ **Dijkstra's Shortest Path Algorithm** - Graph-based path finding
- ✅ **Live OSRM Routing** - Real-world routes with turn-by-turn directions
- ✅ **Interactive Web Frontend** - Beautiful UI for non-technical users
- ✅ **Folium Maps** - Interactive route visualization
- ✅ **Custom Locations** - Add and manage your own cities
- ✅ **Multi-Stop Routing** - Plan routes with waypoints
- ✅ **Auto-Updating Maps** - Real-time map refresh
- ✅ **Distance & Time Estimates** - Automatic calculations

## Quick Start

### Option 1: Web Frontend (Recommended)

```bash
# Install dependencies
pip install -r requirements.txt

# Start the web server
python web_frontend.py

# Open browser to http://localhost:5000
```

### Option 2: Command Line

```bash
# Find a route (Pune to Mumbai)
python main.py --mode live --no-prompt --source Pune --destination Mumbai

# With waypoints
python main.py --mode live --no-prompt --source Pune --destination Mumbai --via "Nashik,Aurangabad"

# Interactive mode
python main.py
```

### Option 3: Add Custom Cities

```bash
# Manage your city database
python add_locations.py
```

## Directory Structure

```
lewis-navigator/
├── web_frontend.py              # Flask web server
├── main.py                      # Core navigator engine
├── add_locations.py             # City management tool
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── templates/
│   └── navigator.html          # Web interface
├── locations.json              # Custom cities database
└── live_route_map.html         # Generated route map
```

## Available Cities

**Built-in (12 cities):**
- Aurangabad, Bengaluru, Bhopal, Chennai
- Hyderabad, Indore, Jaipur, Mumbai
- Nagpur, Nashik, Pune, Surat

**Add more:** Use `python add_locations.py`

## Installation

### Requirements
- Python 3.7+
- Flask
- NetworkX
- Requests
- Folium

### Setup

```bash
# Clone or download the repository
cd lewis-navigator

# Install dependencies
pip install -r requirements.txt

# Start the application
python web_frontend.py
```

## Usage

### Web Interface

1. Start the server: `python web_frontend.py`
   - ✅ Backend starts automatically
   - ✅ Browser opens automatically on localhost:5000
   - ✅ Shows your IP address for network access

2. **On the same device:** 
   - Open: `http://localhost:5000`

3. **On another device (same network):**
   - Check the terminal for your IP address (e.g., `http://192.168.x.x:5000`)
   - Both devices must be on the same network
   - Enter that address in any browser

4. Use the web interface:
   - Select starting city (dropdown)
   - Select destination city (dropdown)
   - Click "Find Route"
   - View interactive map with results

**Features in Web Interface:**
- 🎯 Dropdown city selection (no typing!)
- ⇅ Swap button for quick reversals
- 📌 Optional waypoints for multi-stop routes
- 📊 Real-time distance and time calculations
- 🗺️ Interactive Folium maps
- 🔄 Auto-updating every 2 seconds
- 🌐 Access from any device on your network

### Command Line

```bash
# Simple route
python main.py --mode live --no-prompt --source Pune --destination Mumbai

# With waypoints
python main.py --mode live --no-prompt --source Pune --destination Mumbai --via "Nashik"

# Interactive mode
python main.py

# View all options
python main.py --help
```

### Add Custom Cities

```bash
python add_locations.py
```

Menu options:
1. Add single city
2. Add batch of cities
3. Import from JSON file
4. Export to JSON file
5. Delete a city
6. Reset to defaults
7. Generate example file

## API Endpoints

### GET /api/cities
Returns list of available cities.

```bash
curl http://localhost:5000/api/cities
```

### POST /api/route
Calculate a route.

```bash
curl -X POST http://localhost:5000/api/route \
  -H "Content-Type: application/json" \
  -d '{"source": "Pune", "destination": "Mumbai", "via": ""}'
```

### GET /map
Returns the interactive map HTML.

```bash
curl http://localhost:5000/map > route_map.html
```

## Example Routes

```bash
# Pune to Mumbai: 149.4 km, 2h travel time
python main.py --mode live --no-prompt --source Pune --destination Mumbai

# Surat to Nagpur: 537 km, 7h travel time
python main.py --mode live --no-prompt --source Surat --destination Nagpur

# Aurangabad to Bhopal: 600 km, 7h travel time
python main.py --mode live --no-prompt --source Aurangabad --destination Bhopal

# Multi-stop: Pune → Mumbai via Nashik
python main.py --mode live --no-prompt --source Pune --destination Mumbai --via "Nashik"
```

## Technologies Used

- **Backend:** Python, Flask
- **Routing:** OSRM (Open Source Routing Machine)
- **Algorithms:** Dijkstra's shortest path
- **Visualization:** NetworkX, Folium, Matplotlib
- **Frontend:** HTML5, CSS3, JavaScript
- **Data:** JSON

## How It Works

1. **Graph Construction:** Builds a network of Indian cities with distances
2. **Dijkstra Algorithm:** Finds shortest path between two cities
3. **OSRM Integration:** Fetches real-world routing data
4. **Map Generation:** Creates interactive Folium maps
5. **Web Frontend:** Provides user-friendly interface

## Output Files

- `live_route_map.html` - Interactive map with current route
- `locations.json` - Custom city coordinates database

## Troubleshooting

### Port 5000 Already in Use
```bash
# Use a different port by editing web_frontend.py
# Change: app.run(port=5000)
# To: app.run(port=5001)
```

### City Not Found
- Add the city: `python add_locations.py`
- Refresh the web page

### Map Not Updating
- Press F5 to manually refresh
- Check browser cache

### OSRM Connection Issues
- Ensure internet connection
- Try different city pair
- Check OSRM API status

## Development

### Project Structure

```
src/
├── web_frontend.py    # Flask app & API
├── main.py           # Core navigator
└── add_locations.py  # City manager

templates/
└── navigator.html    # Web UI

data/
└── locations.json    # City coordinates
```

### Adding Features

1. **New cities:** Use `add_locations.py`
2. **Custom routing:** Modify `main.py`
3. **UI changes:** Edit `templates/navigator.html`
4. **API endpoints:** Add to `web_frontend.py`

## API Key Setup

OSRM is free and doesn't require API keys. However, for OpenRouteService:

1. Get API key from [openrouteservice.org](https://openrouteservice.org)
2. Set environment variable: `set ORS_API_KEY=your_key`
3. Or update in `main.py`: `DEFAULT_ORS_API_KEY = "your_key"`

## Performance

- Route calculation: 2-5 seconds
- Map generation: 1-2 seconds
- Web response: < 1 second

## Limitations

- Works within India primarily
- OSRM has routing limits for very long distances
- Requires internet for OSRM and map tiles

## Future Enhancements

- [ ] Real-time traffic data
- [ ] Multiple routing algorithms
- [ ] Route history tracking
- [ ] Favorite locations
- [ ] Mobile app
- [ ] Route sharing
- [ ] Export to PDF

## License

This project is open source and available for personal and commercial use.

## Author

**Lewis** - Engineered, Designed and Tested

## Support

For issues or questions:
1. Check the documentation files
2. Review the code comments
3. Test with different cities
4. Check terminal output for error messages

## Credits

- OSRM for routing
- Folium for interactive maps
- NetworkX for graph algorithms
- Flask for web framework

---

**Last Updated:** November 2025

**Version:** 1.0.0

**Status:** Production Ready ✅
