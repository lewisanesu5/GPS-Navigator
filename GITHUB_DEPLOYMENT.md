# Lewis Navigator - GitHub Repository Guidelines

## Pre-Deployment Checklist

Before pushing to GitHub for Render deployment:

### ✅ Configuration Files
- [x] `Procfile` - Process type configuration
- [x] `render.yaml` - Render-specific configuration
- [x] `requirements.txt` - Python dependencies with versions
- [x] `web_frontend.py` - Main Flask application (production-ready)

### ✅ Frontend Assets
- [x] `templates/navigator.html` - Main UI (2,429 lines)
- [x] `service-worker.js` - PWA offline support
- [x] `manifest.json` - PWA installation metadata

### ✅ Environment Setup
```bash
# Required Python version
python 3.13+

# Required packages (auto-installed from requirements.txt)
Flask>=3.0.0
gunicorn>=21.2.0
```

## GitHub Setup

### 1. Initialize Git Repository
```powershell
cd c:\Users\Dylan\Desktop\NAVIGATOR
git init
git add .
git commit -m "Initial commit: Lewis Navigator PWA with all features"
```

### 2. Create GitHub Repository
- Go to https://github.com/new
- Create repository name: `lewis-navigator`
- Initialize without README (you already have one)
- Copy the remote URL

### 3. Connect and Push
```powershell
git remote add origin https://github.com/YourUsername/lewis-navigator.git
git branch -M main
git push -u origin main
```

## Render Deployment

### 1. Connect Repository
- Go to https://dashboard.render.com
- Click "New +" → "Web Service"
- Connect your GitHub account
- Select `lewis-navigator` repository

### 2. Configure Service
- **Name**: lewis-navigator
- **Runtime**: Python 3.13
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn web_frontend:app`

### 3. Environment Variables
In Render dashboard, add:
```
FLASK_ENV=production
```

### 4. Deploy
- Click "Create Web Service"
- Render will automatically deploy when you push to GitHub
- Access your app at: `https://lewis-navigator.onrender.com`

## File Organization for Deployment

```
lewis-navigator/
├── .gitignore                 # Exclude unnecessary files
├── Procfile                   # Deployment configuration
├── render.yaml                # Render-specific config
├── requirements.txt           # Python dependencies
├── web_frontend.py            # Main Flask app
├── templates/
│   └── navigator.html         # Frontend UI
├── service-worker.js          # PWA support
├── manifest.json              # PWA metadata
├── README.md                  # Project documentation
├── DEPLOYMENT_GUIDE.md        # Deployment instructions
└── (other files)
```

## What Gets Excluded (.gitignore)

The following should be in `.gitignore`:
```
__pycache__/
*.pyc
.env
*.db
node_modules/
```

## Testing Before Push

### Local Test
```powershell
python web_frontend.py
```
Visit `http://localhost:5000` and verify:
- [ ] All 16 voice commands work
- [ ] Trip history saves
- [ ] Favorites persist
- [ ] CSV export works
- [ ] Social sharing modals appear
- [ ] 3D visualization renders
- [ ] Service worker registers
- [ ] Offline mode works

### Production Simulation
```powershell
pip install gunicorn
gunicorn web_frontend:app --bind 0.0.0.0:5000
```

## Continuous Deployment

After first deployment, any push to `main` branch automatically redeploys:
```powershell
git add .
git commit -m "Feature: Add new voice command"
git push origin main
# Render automatically rebuilds and deploys
```

## Monitoring & Logs

In Render dashboard:
- View real-time logs
- Monitor CPU/Memory usage
- Check deployment status
- View uptime statistics

## Common Issues

### App Won't Start
- Check logs in Render dashboard
- Verify `requirements.txt` has all dependencies
- Ensure `web_frontend.py` uses `os.environ.get('PORT')`

### Static Files Not Loading
- Verify file paths in `web_frontend.py`
- Check that `templates/` and other static files are committed to Git

### Service Worker Issues
- Verify routes in Flask app:
  - `/service-worker.js` returns correct MIME type
  - `/manifest.json` returns correct MIME type

## Next Steps

1. ✅ Create GitHub repository
2. ✅ Push code to GitHub
3. ✅ Connect to Render
4. ✅ Monitor first deployment
5. ✅ Share live link: `https://lewis-navigator.onrender.com`

