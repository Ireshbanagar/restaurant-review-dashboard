"""
Sentiment analysis module using VADER for restaurant reviews.
"""

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

class SentimentAnalyzer:
    def __init__(self):
        self.analyzer = SentimentIntensityAnalyzer()
    
    def analyze_review(self, text):
        """
        Analyze sentiment of a single review text.
        Returns sentiment scores and category.
        """
        if not text or not isinstance(text, str):
            return {
                'compound': 0.0,
                'positive': 0.0,
                'negative': 0.0,
                'neutral': 1.0,
                'category': 'neutral'
            }
        
        scores = self.analyzer.polarity_scores(text)
        category = self.categorize_sentiment(scores['compound'])
        
        return {
            'compound': scores['compound'],
            'positive': scores['pos'],
            'negative': scores['neg'],
            'neutral': scores['neu'],
            'category': category
        }
    
    def categorize_sentiment(self, compound_score):
        """
        Categorize sentiment based on compound score.
        """
        if compound_score >= 0.05:
            return 'positive'
        elif compound_score <= -0.05:
            return 'negative'
        else:
            return 'neutral'
    
    def batch_analyze(self, reviews):
        """
        Process multiple reviews efficiently.
        """
        results = []
        for review in reviews:
            if isinstance(review, dict) and 'text' in review:
                sentiment = self.analyze_review(review['text'])
                review_with_sentiment = review.copy()
                review_with_sentiment['sentiment'] = sentiment
                results.append(review_with_sentiment)
            elif isinstance(review, str):
                sentiment = self.analyze_review(review)
                results.append({
                    'text': review,
                    'sentiment': sentiment
                })
        return results