# Deployment Guide

This guide covers different ways to deploy the Restaurant Review Dashboard to various platforms.

## 🚀 Local Development

### Quick Start
```bash
# Clone the repository
git clone https://github.com/yourusername/restaurant-review-dashboard.git
cd restaurant-review-dashboard

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

Access at: `http://localhost:8000`

## ☁️ Cloud Deployment Options

### 1. Heroku (Recommended for beginners)

#### Prerequisites
- Heroku account
- Heroku CLI installed

#### Steps
1. **Create Procfile**:
   ```
   web: python app.py
   ```

2. **Update app.py for Heroku**:
   ```python
   if __name__ == '__main__':
       port = int(os.environ.get('PORT', 8000))
       app.run(host='0.0.0.0', port=port, debug=False)
   ```

3. **Deploy**:
   ```bash
   heroku create your-app-name
   git push heroku main
   heroku open
   ```

### 2. Railway

#### Steps
1. Connect your GitHub repository to Railway
2. Railway will automatically detect the Python app
3. Set environment variables if needed
4. Deploy with one click

### 3. Render

#### Steps
1. Connect your GitHub repository
2. Choose "Web Service"
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `python app.py`
5. Deploy

### 4. PythonAnywhere

#### Steps
1. Upload your code to PythonAnywhere
2. Create a new web app
3. Configure WSGI file:
   ```python
   import sys
   path = '/home/yourusername/restaurant-review-dashboard'
   if path not in sys.path:
       sys.path.append(path)
   
   from app import app as application
   ```

### 5. Google Cloud Platform

#### Using App Engine
1. **Create app.yaml**:
   ```yaml
   runtime: python311
   
   env_variables:
     FLASK_ENV: production
   
   automatic_scaling:
     min_instances: 1
     max_instances: 10
   ```

2. **Deploy**:
   ```bash
   gcloud app deploy
   ```

### 6. AWS (Amazon Web Services)

#### Using Elastic Beanstalk
1. **Install EB CLI**
2. **Initialize**:
   ```bash
   eb init
   eb create production
   eb deploy
   ```

#### Using EC2
1. Launch EC2 instance
2. Install Python and dependencies
3. Clone repository
4. Use nginx + gunicorn for production
5. Configure security groups for port 8000

## 🐳 Docker Deployment

### Create Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "app.py"]
```

### Build and Run
```bash
# Build image
docker build -t restaurant-dashboard .

# Run container
docker run -p 8000:8000 restaurant-dashboard
```

### Docker Compose
```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - FLASK_ENV=production
```

## 🔧 Production Configuration

### Environment Variables
```bash
export FLASK_ENV=production
export FLASK_DEBUG=False
export PORT=8000
```

### Security Considerations
1. **Disable Debug Mode**: Set `debug=False` in production
2. **Use HTTPS**: Configure SSL certificates
3. **Environment Variables**: Store sensitive data in environment variables
4. **Rate Limiting**: Implement rate limiting for API endpoints
5. **CORS**: Configure CORS if needed for cross-origin requests

### Performance Optimization
1. **Use Production WSGI Server**:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:8000 app:app
   ```

2. **Enable Caching**: Implement Redis or Memcached
3. **CDN**: Use CDN for static assets
4. **Monitoring**: Add application monitoring (New Relic, DataDog)

## 📊 Monitoring and Logging

### Health Checks
The application includes a health endpoint: `/health`

### Logging
```python
import logging
logging.basicConfig(level=logging.INFO)
```

### Monitoring Tools
- **Application Performance**: New Relic, DataDog
- **Uptime Monitoring**: Pingdom, UptimeRobot
- **Error Tracking**: Sentry, Rollbar

## 🔄 CI/CD Pipeline

### GitHub Actions Example
```yaml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.11
    - name: Install dependencies
      run: pip install -r requirements.txt
    - name: Run tests
      run: python -m pytest
    - name: Deploy to Heroku
      uses: akhileshns/heroku-deploy@v3.12.12
      with:
        heroku_api_key: ${{secrets.HEROKU_API_KEY}}
        heroku_app_name: "your-app-name"
        heroku_email: "your-email@example.com"
```

## 🌐 Custom Domain

### Steps for Custom Domain
1. **Purchase Domain**: From registrar (GoDaddy, Namecheap, etc.)
2. **Configure DNS**: Point to your hosting platform
3. **SSL Certificate**: Enable HTTPS (Let's Encrypt, Cloudflare)
4. **Update Configuration**: Update any hardcoded URLs

## 📱 Mobile Optimization

The dashboard is already responsive, but for mobile apps:
1. **Progressive Web App (PWA)**: Add service worker and manifest
2. **Mobile App**: Use frameworks like React Native or Flutter
3. **API-First**: The existing API endpoints can serve mobile apps

## 🔍 Troubleshooting

### Common Issues
1. **Port Already in Use**: Change port in app.py
2. **Module Not Found**: Ensure all dependencies are installed
3. **API Connection Issues**: Check external API availability
4. **Static Files Not Loading**: Verify static file paths

### Debug Mode
For troubleshooting, enable debug mode:
```python
app.run(debug=True)
```

## 📞 Support

For deployment issues:
1. Check the platform-specific documentation
2. Review application logs
3. Test locally first
4. Create an issue in the GitHub repository

---

Choose the deployment option that best fits your needs and technical expertise. The application is designed to be platform-agnostic and should work on most Python hosting services.