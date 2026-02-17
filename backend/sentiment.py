from textblob import TextBlob

class SentimentAnalyzer:
    def __init__(self):
        print("Initializing TextBlob Sentiment Analyzer...")
        # TextBlob requires no heavy model loading!

    def analyze(self, text):
        if not text or len(text.strip()) < 2:
            return {"sentiment": "neutral", "score": 0.0}

        try:
            # Custom overrides for business logic failures
            lower_text = text.lower()
            if "too high" in lower_text or "expensive" in lower_text or "hate" in lower_text or "problem" in lower_text:
                return {"sentiment": "negative", "score": 0.9}
            
            if "like" in lower_text or "love" in lower_text or "great" in lower_text or "good" in lower_text:
                return {"sentiment": "positive", "score": 0.9}

            blob = TextBlob(text)
            polarity = blob.sentiment.polarity # -1.0 to 1.0
            subjectivity = blob.sentiment.subjectivity
            
            # Map polarity to label
            # > 0.1 positive
            # < -0.1 negative
            # else neutral
            
            if polarity > 0.1:
                label = "positive"
            elif polarity < -0.1:
                label = "negative"
            else:
                label = "neutral"
                
            # Normalize score to 0.0 - 1.0 for compatibility
            # abs(polarity) isn't exactly confidence, but works for hackathon
            score = 0.5 + (abs(polarity) / 2) 

            return {"sentiment": label, "score": score}

        except Exception as e:
            print(f"Sentiment Error: {e}")
            return {"sentiment": "neutral", "score": 0.0}

if __name__ == "__main__":
    analyzer = SentimentAnalyzer()
    print(analyzer.analyze("I hate this pricing!"))
    print(analyzer.analyze("This is wonderful."))
