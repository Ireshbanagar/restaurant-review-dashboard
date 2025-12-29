from flask import Flask, render_template, jsonify
import os
from api_client import api_client
from data_processor import DataProcessor

app = Flask(__name__)
data_processor = DataProcessor()

@app.route('/')
def dashboard():
    """Serve the main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/restaurants')
def get_restaurants():
    """Return processed restaurant data as JSON"""
    try:
        # Fetch raw data from external API
        raw_data = api_client.fetch_restaurant_data()
        
        if raw_data and 'error' in raw_data:
            return jsonify({
                "error": True,
                "message": raw_data['message'],
                "restaurants": []
            }), 500
        
        # Process the data
        if raw_data and 'restaurants' in raw_data:
            processed_data = data_processor.calculate_metrics(raw_data['restaurants'])
            return jsonify(processed_data)
        elif raw_data and isinstance(raw_data, list):
            # Handle case where API returns array directly
            processed_data = data_processor.calculate_metrics(raw_data)
            return jsonify(processed_data)
        else:
            return jsonify({
                "error": True,
                "message": "No restaurant data available",
                "restaurants": []
            }), 404
            
    except Exception as e:
        return jsonify({
            "error": True,
            "message": f"Error processing restaurant data: {str(e)}",
            "restaurants": []
        }), 500

@app.route('/api/metrics')
def get_metrics():
    """Return aggregated metrics"""
    try:
        # Fetch and process data
        raw_data = api_client.fetch_restaurant_data()
        
        if raw_data and 'error' in raw_data:
            return jsonify({
                "error": True,
                "message": raw_data['message'],
                "metrics": {}
            }), 500
        
        # Process the data and extract metrics
        if raw_data and 'restaurants' in raw_data:
            processed_data = data_processor.calculate_metrics(raw_data['restaurants'])
            chart_data = data_processor.prepare_chart_data(processed_data)
            return jsonify({
                "overall_metrics": processed_data['overall_metrics'],
                "chart_data": chart_data
            })
        elif raw_data and isinstance(raw_data, list):
            processed_data = data_processor.calculate_metrics(raw_data)
            chart_data = data_processor.prepare_chart_data(processed_data)
            return jsonify({
                "overall_metrics": processed_data['overall_metrics'],
                "chart_data": chart_data
            })
        else:
            return jsonify({
                "error": True,
                "message": "No data available for metrics",
                "metrics": {}
            }), 404
            
    except Exception as e:
        return jsonify({
            "error": True,
            "message": f"Error calculating metrics: {str(e)}",
            "metrics": {}
        }), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "message": "Restaurant Review Dashboard is running"
    })

if __name__ == '__main__':
    print("Starting Restaurant Review Dashboard on port 8000")
    # Run on port 8000 as specified in requirements
    app.run(host='0.0.0.0', port=8000, debug=True)