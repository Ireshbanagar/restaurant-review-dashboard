"""
Data processing module for restaurant metrics calculation.
"""

from collections import Counter
import re
from sentiment_analyzer import SentimentAnalyzer

class DataProcessor:
    def __init__(self):
        self.sentiment_analyzer = SentimentAnalyzer()
    
    def calculate_metrics(self, restaurant_data):
        """
        Calculate comprehensive metrics for restaurant data.
        """
        if not restaurant_data or not isinstance(restaurant_data, list):
            return {
                'restaurants': [],
                'overall_metrics': self._get_empty_overall_metrics()
            }
        
        processed_restaurants = []
        all_reviews = []
        
        for restaurant in restaurant_data:
            if not isinstance(restaurant, dict):
                continue
                
            processed_restaurant = self._process_single_restaurant(restaurant)
            processed_restaurants.append(processed_restaurant)
            
            # Collect all reviews for overall metrics
            if 'reviews' in processed_restaurant:
                all_reviews.extend(processed_restaurant['reviews'])
        
        overall_metrics = self._calculate_overall_metrics(processed_restaurants, all_reviews)
        
        return {
            'restaurants': processed_restaurants,
            'overall_metrics': overall_metrics
        }
    
    def _process_single_restaurant(self, restaurant):
        """
        Process a single restaurant's data.
        """
        processed = restaurant.copy()
        reviews = restaurant.get('reviews', [])
        
        # Analyze sentiment for all reviews
        if reviews:
            processed['reviews'] = self.sentiment_analyzer.batch_analyze(reviews)
        else:
            processed['reviews'] = []
        
        # Calculate restaurant-specific metrics
        processed['metrics'] = self._calculate_restaurant_metrics(processed['reviews'])
        
        return processed
    
    def _calculate_restaurant_metrics(self, reviews):
        """
        Calculate metrics for a single restaurant.
        """
        if not reviews:
            return {
                'average_rating': 0.0,
                'total_reviews': 0,
                'sentiment_distribution': {'positive': 0, 'negative': 0, 'neutral': 0},
                'common_themes': []
            }
        
        # Calculate average rating
        ratings = [r.get('rating', 0) for r in reviews if 'rating' in r]
        average_rating = sum(ratings) / len(ratings) if ratings else 0.0
        
        # Calculate sentiment distribution
        sentiment_counts = {'positive': 0, 'negative': 0, 'neutral': 0}
        for review in reviews:
            if 'sentiment' in review and 'category' in review['sentiment']:
                category = review['sentiment']['category']
                if category in sentiment_counts:
                    sentiment_counts[category] += 1
        
        # Extract common themes
        common_themes = self._extract_themes(reviews)
        
        return {
            'average_rating': round(average_rating, 2),
            'total_reviews': len(reviews),
            'sentiment_distribution': sentiment_counts,
            'common_themes': common_themes
        }
    
    def _calculate_overall_metrics(self, restaurants, all_reviews):
        """
        Calculate overall metrics across all restaurants.
        """
        if not restaurants:
            return self._get_empty_overall_metrics()
        
        # Calculate overall averages
        total_restaurants = len(restaurants)
        all_ratings = []
        total_reviews_count = 0
        overall_sentiment_counts = {'positive': 0, 'negative': 0, 'neutral': 0}
        
        for restaurant in restaurants:
            if 'metrics' in restaurant:
                metrics = restaurant['metrics']
                if metrics['total_reviews'] > 0:
                    all_ratings.append(metrics['average_rating'])
                total_reviews_count += metrics['total_reviews']
                
                # Aggregate sentiment counts
                for sentiment, count in metrics['sentiment_distribution'].items():
                    if sentiment in overall_sentiment_counts:
                        overall_sentiment_counts[sentiment] += count
        
        average_rating_across_all = sum(all_ratings) / len(all_ratings) if all_ratings else 0.0
        
        # Calculate sentiment percentages
        total_sentiment_reviews = sum(overall_sentiment_counts.values())
        sentiment_percentages = {}
        if total_sentiment_reviews > 0:
            for sentiment, count in overall_sentiment_counts.items():
                sentiment_percentages[f"{sentiment}_percentage"] = round((count / total_sentiment_reviews) * 100, 1)
        else:
            sentiment_percentages = {'positive_percentage': 0.0, 'negative_percentage': 0.0, 'neutral_percentage': 0.0}
        
        return {
            'total_restaurants': total_restaurants,
            'average_rating_across_all': round(average_rating_across_all, 2),
            'total_reviews_count': total_reviews_count,
            'sentiment_summary': sentiment_percentages
        }
    
    def _extract_themes(self, reviews):
        """
        Extract common themes from review texts.
        """
        if not reviews:
            return []
        
        # Combine all review texts
        all_text = ""
        for review in reviews:
            if 'text' in review and review['text']:
                all_text += " " + review['text'].lower()
        
        if not all_text.strip():
            return []
        
        # Simple keyword extraction
        # Remove common words and extract meaningful terms
        common_words = {'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'a', 'an', 'is', 'was', 'are', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her', 'us', 'them', 'my', 'your', 'his', 'her', 'its', 'our', 'their'}
        
        # Extract words (simple approach)
        words = re.findall(r'\b[a-zA-Z]{3,}\b', all_text)
        filtered_words = [word for word in words if word not in common_words]
        
        # Get most common themes
        word_counts = Counter(filtered_words)
        common_themes = [word for word, count in word_counts.most_common(5) if count > 1]
        
        return common_themes
    
    def _get_empty_overall_metrics(self):
        """
        Return empty overall metrics structure.
        """
        return {
            'total_restaurants': 0,
            'average_rating_across_all': 0.0,
            'total_reviews_count': 0,
            'sentiment_summary': {
                'positive_percentage': 0.0,
                'negative_percentage': 0.0,
                'neutral_percentage': 0.0
            }
        }
    
    def prepare_chart_data(self, processed_data):
        """
        Format data for visualization components.
        """
        if not processed_data or 'restaurants' not in processed_data:
            return {'restaurants': [], 'overall': {}}
        
        chart_data = {
            'restaurants': [],
            'overall': processed_data['overall_metrics']
        }
        
        for restaurant in processed_data['restaurants']:
            if 'metrics' in restaurant:
                metrics = restaurant['metrics']
                chart_data['restaurants'].append({
                    'name': restaurant.get('name', 'Unknown'),
                    'rating': metrics['average_rating'],
                    'review_count': metrics['total_reviews'],
                    'sentiment_distribution': metrics['sentiment_distribution']
                })
        
        return chart_data