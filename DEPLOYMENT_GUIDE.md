# Lewis Navigator - Route Planning Application

Enterprise-grade route planning application with PWA support, offline capability, and comprehensive analytics.

## Features

### 🎙️ Voice Commands (16 total)
- **Route Commands**: Find route, swap cities, clear form, show history
- **Info Commands**: Show traffic, distance info, time estimate, cost estimate  
- **City Commands**: Next waypoint, check weather, show alternates
- **Action Commands**: Share route, download route, save favorite, export CSV

### 📊 Advanced Analytics
- Trip history with timestamps and statistics
- CO₂ emission tracking with tree offset calculations
- Cost breakdown (fuel, maintenance, tolls)
- Environmental impact dashboard
- Route comparison (Road, Train, Air, Bike)

### 🤝 Social Features
- Share routes on Twitter, Facebook, WhatsApp
- Copy route link to clipboard
- Save favorite routes
- Export trip history to CSV
- Multi-platform sharing support

### 🎨 Advanced UI
- 3D route visualization with Canvas
- Trip history modal with load functionality
- Analytics dashboard with multiple tabs
- Route comparison modal with metrics
- Responsive design with mobile optimization

### 🌐 PWA & Offline Support
- Service Worker for offline functionality
- Web App Manifest for installation
- Cache-first strategy for fast loading
- Background sync for data synchronization
- Works as standalone mobile app

### 📱 Mobile Optimized
- Responsive design (<768px breakpoint)
- Mobile menu toggle
- Touch-friendly buttons and spacing
- App shortcuts for quick access
- Fullscreen PWA mode

### 🔗 Real API Integration
- Weather data endpoint
- Traffic status API
- Fuel prices feed
- Toll calculation service
- CO₂ emission calculations

## Deployment

### Local Development
```bash
pip install -r requirements.txt
python web_frontend.py
```
Visit `http://localhost:5000`

### Render Deployment
1. Push to GitHub repository
2. Connect repository to Render
3. Configure build settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn web_frontend:app`
4. Deploy!

### Environment Variables
- `PORT` - Server port (default: 5000)
- `FLASK_ENV` - Flask environment (production/development)

## File Structure
```
.
├── web_frontend.py           # Main Flask application
├── templates/
│   └── navigator.html        # Main UI (2,429 lines)
├── service-worker.js         # PWA offline support
├── manifest.json             # PWA metadata
├── requirements.txt          # Python dependencies
├── Procfile                  # Heroku/Render deployment
├── render.yaml              # Render configuration
└── README.md                # This file
```

## Technologies
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Flask (Python 3.13)
- **PWA**: Service Worker, Web App Manifest
- **APIs**: Weather, Traffic, Fuel Prices, Tolls, Emissions
- **Voice**: Web Speech API
- **Storage**: LocalStorage for offline data

## Voice Commands

Speak clearly for best results:

**Route Planning**
- "find route from [city1] to [city2]"
- "swap cities"
- "clear form"
- "show trip history"

**Information**
- "show traffic"
- "distance info"
- "time estimate"
- "cost estimate"

**Exploration**
- "next waypoint"
- "check weather"
- "show alternates"

**Actions**
- "share route"
- "download route"
- "save favorite"
- "export csv"

## Browser Support
- Chrome/Chromium (recommended)
- Firefox
- Safari (iOS 15+)
- Edge

## License
© 2025 Lewis Navigator

## Contributing
Pull requests welcome! Please ensure all tests pass before submitting.

## Support
For issues, feature requests, or questions, please open an issue on GitHub.
