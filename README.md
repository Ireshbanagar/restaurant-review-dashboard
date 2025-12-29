# Restaurant Review Dashboard

A modern web-based dashboard application that aggregates and visualizes restaurant review data from an external API. Features real-time sentiment analysis, interactive visualizations, and a beautiful glassmorphism UI design.

![Dashboard Preview](https://img.shields.io/badge/Status-Live-brightgreen) ![Python](https://img.shields.io/badge/Python-3.11+-blue) ![Flask](https://img.shields.io/badge/Flask-2.3.3-red) ![License](https://img.shields.io/badge/License-MIT-yellow)

## 🌟 Features

- **Real-time Data Fetching**: Connects to external restaurant API for live data
- **Sentiment Analysis**: Uses VADER sentiment analysis for review text processing
- **Interactive Visualizations**: Chart.js powered charts and graphs
- **Glassmorphism UI**: Modern, translucent design with blur effects
- **Responsive Design**: Works perfectly on desktop and mobile devices
- **No Database Required**: Operates entirely through API aggregation
- **Error Handling**: Graceful error management and user feedback

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/restaurant-review-dashboard.git
   cd restaurant-review-dashboard
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```
   
   Or use the startup script:
   ```bash
   python run.py
   ```

4. **Access the dashboard**:
   Open your browser and navigate to: `http://localhost:8000`

## 📊 Dashboard Features

### Real-time Metrics
- Total number of restaurants
- Average rating across all restaurants
- Total review count
- Positive sentiment percentage

### Interactive Charts
- **Sentiment Distribution**: Pie chart showing positive/negative/neutral sentiment breakdown
- **Rating Distribution**: Bar chart displaying restaurant ratings (1-5 stars)
- **Restaurant Comparison**: Dual-axis chart comparing ratings and review counts

### Restaurant Details
- Individual restaurant cards with key metrics
- Star ratings and review counts
- Sentiment analysis breakdown per restaurant

## 🏗️ Project Structure

```
restaurant-review-dashboard/
├── app.py                 # Main Flask application
├── api_client.py          # External API client
├── data_processor.py      # Data processing and metrics calculation
├── sentiment_analyzer.py  # VADER sentiment analysis
├── requirements.txt       # Python dependencies
├── run.py                # Startup script
├── .gitignore            # Git ignore rules
├── README.md             # Project documentation
├── static/
│   ├── css/
│   │   └── glassmorphism.css  # Glassmorphism styling
│   └── js/
│       └── charts.js      # Chart.js visualizations
├── templates/
│   └── dashboard.html     # Main dashboard template
└── .kiro/
    └── specs/             # Project specifications and requirements
```

## 🔌 API Endpoints

- `GET /` - Main dashboard page
- `GET /api/restaurants` - Processed restaurant data with sentiment analysis
- `GET /api/metrics` - Aggregated metrics and chart data
- `GET /health` - Health check endpoint

## 🛠️ Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Charts**: Chart.js
- **Sentiment Analysis**: VADER Sentiment
- **HTTP Client**: Requests
- **Styling**: Custom Glassmorphism CSS

## ⚙️ Configuration

The application is configured to:
- Run on port 8000
- Connect to: `https://95znuxza6l.execute-api.us-west-2.amazonaws.com/prod/api/data`
- Use in-memory caching only (no persistent storage)
- Refresh data every 5 minutes

## 🎨 UI Design

The dashboard features a modern **glassmorphism** design with:
- Translucent glass-like components
- Backdrop blur effects
- Subtle transparency and shadows
- Responsive grid layouts
- Interactive hover effects
- Mobile-friendly design

## 📋 Requirements Fulfilled

- ✅ API Data Integration (Requirements 1.1-1.4)
- ✅ Sentiment Analysis (Requirements 2.1-2.4)
- ✅ Interactive Visualizations (Requirements 3.1-3.5)
- ✅ Key Metrics Display (Requirements 4.1-4.4)
- ✅ Glassmorphism UI (Requirements 5.1-5.3)
- ✅ Flask Web Server (Requirements 6.1-6.5)
- ✅ No Database Requirement (Requirements 7.1-7.4)

## 🔧 Development

This project follows a spec-driven development approach with:
- Comprehensive requirements documentation
- Detailed design specifications
- Property-based testing considerations
- Incremental task-based implementation

### Development Server

The application runs in debug mode by default for development:
```bash
python app.py
```

Access the development server at `http://localhost:8000`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- VADER Sentiment Analysis for robust sentiment processing
- Chart.js for beautiful and interactive visualizations
- Flask framework for rapid web development
- The glassmorphism design trend for modern UI inspiration

## 📞 Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/yourusername/restaurant-review-dashboard/issues) page
2. Create a new issue with detailed information
3. Include error messages and steps to reproduce

---

**Built with ❤️ using Python Flask and modern web technologies**