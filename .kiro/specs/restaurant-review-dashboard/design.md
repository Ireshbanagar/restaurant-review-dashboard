# Design Document: Restaurant Review Dashboard

## Overview

The Restaurant Review Dashboard is a Python Flask web application that aggregates restaurant data from an external API and presents it through an interactive, glassmorphism-styled interface. The system focuses on real-time data visualization, sentiment analysis, and key metrics presentation without requiring local data storage.

## Architecture

The application follows a layered architecture pattern:

```
┌─────────────────────────────────────────┐
│           Frontend Layer                │
│  (HTML/CSS/JS with Glassmorphism UI)   │
└─────────────────────────────────────────┘
                    │
┌─────────────────────────────────────────┐
│           Flask Server Layer            │
│     (Routes, Templates, Static Files)   │
└─────────────────────────────────────────┘
                    │
┌─────────────────────────────────────────┐
│         Business Logic Layer            │
│  (Data Processing, Sentiment Analysis)  │
└─────────────────────────────────────────┘
                    │
┌─────────────────────────────────────────┐
│           Data Access Layer             │
│        (API Client, Data Fetching)      │
└─────────────────────────────────────────┘
                    │
┌─────────────────────────────────────────┐
│           External API                  │
│  (Restaurant Data Source)               │
└─────────────────────────────────────────┘
```

## Components and Interfaces

### 1. Flask Application (`app.py`)
- **Purpose**: Main application entry point and route definitions
- **Key Routes**:
  - `GET /` - Serves the main dashboard page
  - `GET /api/restaurants` - Returns processed restaurant data as JSON
  - `GET /api/metrics` - Returns aggregated metrics
- **Dependencies**: Flask, requests, json

### 2. API Client (`api_client.py`)
- **Purpose**: Handles all external API communication
- **Key Methods**:
  - `fetch_restaurant_data()` - Retrieves raw data from external API
  - `handle_api_errors()` - Manages connection failures and timeouts
- **Configuration**: Base URL, timeout settings, retry logic
- **Error Handling**: Graceful degradation with user-friendly messages

### 3. Sentiment Analyzer (`sentiment_analyzer.py`)
- **Purpose**: Processes review text to determine sentiment
- **Library Choice**: VADER (Valence Aware Dictionary and sEntiment Reasoner)
  - Better for social media-style text and customer reviews
  - Handles emojis, capitalization, and punctuation effectively
  - Provides compound scores for easy categorization
- **Key Methods**:
  - `analyze_review(text)` - Returns sentiment scores
  - `categorize_sentiment(compound_score)` - Maps scores to positive/negative/neutral
  - `batch_analyze(reviews)` - Processes multiple reviews efficiently

### 4. Data Processor (`data_processor.py`)
- **Purpose**: Transforms raw API data into dashboard-ready format
- **Key Methods**:
  - `calculate_metrics(restaurant_data)` - Computes averages, counts, themes
  - `prepare_chart_data(processed_data)` - Formats data for visualization
  - `extract_themes(reviews)` - Identifies common keywords and topics

### 5. Visualization Engine (`static/js/charts.js`)
- **Purpose**: Generates interactive charts and graphs
- **Library Choice**: Chart.js for lightweight, responsive charts
- **Chart Types**:
  - Pie charts for rating distributions
  - Bar charts for review counts
  - Doughnut charts for sentiment breakdowns
- **Features**: Hover tooltips, responsive design, dynamic updates

### 6. Glassmorphism UI (`static/css/glassmorphism.css`)
- **Purpose**: Implements modern glass-like visual effects
- **Key Properties**:
  - `backdrop-filter: blur(10px)` for frosted glass effect
  - `background: rgba(255, 255, 255, 0.1)` for transparency
  - `border: 1px solid rgba(255, 255, 255, 0.2)` for subtle borders
  - `box-shadow` for depth and floating appearance

## Data Models

### Restaurant Data Structure
```python
{
    "id": "string",
    "name": "string", 
    "rating": "float",
    "review_count": "integer",
    "reviews": [
        {
            "text": "string",
            "rating": "integer",
            "date": "string",
            "sentiment": {
                "compound": "float",
                "positive": "float", 
                "negative": "float",
                "neutral": "float",
                "category": "string"  # positive/negative/neutral
            }
        }
    ],
    "metrics": {
        "average_rating": "float",
        "total_reviews": "integer",
        "sentiment_distribution": {
            "positive": "integer",
            "negative": "integer", 
            "neutral": "integer"
        },
        "common_themes": ["string"]
    }
}
```

### Dashboard State Model
```python
{
    "restaurants": [Restaurant],
    "overall_metrics": {
        "total_restaurants": "integer",
        "average_rating_across_all": "float",
        "total_reviews_count": "integer",
        "sentiment_summary": {
            "positive_percentage": "float",
            "negative_percentage": "float",
            "neutral_percentage": "float"
        }
    },
    "last_updated": "datetime"
}
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: API Data Retrieval
*For any* valid API request, the API_Client should return structured restaurant data containing reviews, ratings, and metadata in the expected format
**Validates: Requirements 1.2**

### Property 2: Error Handling Consistency  
*For any* API failure scenario (timeout, connection error, invalid response), the API_Client should return appropriate error messages without crashing
**Validates: Requirements 1.3**

### Property 3: Sentiment Analysis Completeness
*For any* collection of review texts, the Sentiment_Analyzer should produce sentiment scores for each review and categorize them as positive, negative, or neutral
**Validates: Requirements 2.1, 2.3**

### Property 4: Sentiment Display Accuracy
*For any* restaurant with processed sentiment data, the Dashboard should display percentage breakdowns that sum to 100% and include visual indicators
**Validates: Requirements 2.2, 2.4**

### Property 5: Visualization Generation
*For any* restaurant dataset, the Visualization_Engine should generate appropriate charts (pie charts for ratings, graphs for review counts, visualizations for sentiment data) with interactive hover functionality
**Validates: Requirements 3.1, 3.2, 3.3, 3.4**

### Property 6: Dynamic Chart Updates
*For any* data update event, the Visualization_Engine should refresh all affected charts to reflect the new data
**Validates: Requirements 3.5**

### Property 7: Metrics Calculation Accuracy
*For any* restaurant data, the Dashboard should correctly calculate and display average ratings, total review counts, and common themes extracted from reviews
**Validates: Requirements 4.1, 4.2, 4.3**

### Property 8: Glassmorphism Styling Consistency
*For any* UI component, the Glass_Morph_UI should apply translucent backgrounds, blur effects, and transparency according to glassmorphism design principles
**Validates: Requirements 5.1, 5.2**

### Property 9: API Endpoint Functionality
*For any* valid API request to the Flask server endpoints, the server should respond with appropriate data or error messages
**Validates: Requirements 6.3**

### Property 10: No Persistent Storage
*For any* application operation, the system should not create, read, or write to local database files or persistent storage
**Validates: Requirements 7.1**

### Property 11: Fresh Data Fetching
*For any* data request, the API_Client should make a fresh call to the external API rather than serving cached data from persistent storage
**Validates: Requirements 7.2**

### Property 12: Memory-Only Caching
*For any* caching implementation, the system should use only in-memory storage that does not persist between application restarts
**Validates: Requirements 7.4**

## Error Handling

### API Communication Errors
- **Connection Timeouts**: 30-second timeout with retry logic (3 attempts)
- **Invalid Responses**: JSON parsing errors handled with fallback empty data structure
- **Rate Limiting**: Exponential backoff strategy for API rate limits
- **Network Failures**: Graceful degradation with cached in-memory data when available

### Data Processing Errors
- **Invalid Review Text**: Empty or null reviews handled without breaking sentiment analysis
- **Missing Data Fields**: Default values provided for missing restaurant metadata
- **Calculation Errors**: Division by zero protection in metrics calculations
- **Chart Rendering Failures**: Fallback to simple text displays when visualization fails

### User Interface Errors
- **Browser Compatibility**: Fallback CSS for browsers not supporting backdrop-filter
- **JavaScript Errors**: Progressive enhancement ensuring basic functionality without JS
- **Responsive Design**: Graceful degradation on smaller screens
- **Accessibility**: Alt text and ARIA labels for screen readers

## Testing Strategy

### Dual Testing Approach
The application will use both unit testing and property-based testing for comprehensive coverage:

**Unit Tests**: Verify specific examples, edge cases, and error conditions
- Test specific API response formats
- Verify sentiment analysis with known review examples  
- Test chart generation with sample datasets
- Validate error handling with simulated failures

**Property Tests**: Verify universal properties across all inputs
- Test sentiment analysis across randomly generated review texts
- Verify chart generation with various data sizes and formats
- Test API error handling with different failure scenarios
- Validate metrics calculations with diverse restaurant datasets

### Property-Based Testing Configuration
- **Library**: Hypothesis for Python property-based testing
- **Iterations**: Minimum 100 iterations per property test
- **Test Tagging**: Each property test tagged with format: **Feature: restaurant-review-dashboard, Property {number}: {property_text}**
- **Coverage**: Each correctness property implemented as a single property-based test

### Testing Framework Setup
- **Unit Testing**: pytest for test discovery and execution
- **Property Testing**: Hypothesis integrated with pytest
- **Frontend Testing**: Jest for JavaScript chart functionality
- **Integration Testing**: Flask test client for end-to-end API testing
- **Mock Services**: responses library for mocking external API calls during testing