import React from 'react';

const SentimentBox = ({ sentiment, confidence }) => {
    const getSentimentColor = (sentiment) => {
        switch (sentiment?.toLowerCase()) {
            case 'positive':
                return 'sentiment-positive';
            case 'negative':
                return 'sentiment-negative';
            case 'neutral':
                return 'sentiment-neutral';
            default:
                return 'sentiment-default';
        }
    };

    const formatConfidence = (score) => {
        if (score === undefined || score === null) return '';
        return `${Math.round(score * 100)}%`;
    };

    return (
        <div className={`card sentiment-box ${getSentimentColor(sentiment)}`}>
            <h2>Sentiment</h2>
            <div className="sentiment-value">
                {sentiment ? sentiment.toUpperCase() : '---'}
            </div>
            {confidence !== undefined && (
                <div className="confidence-score">
                    Confidence: {formatConfidence(confidence)}
                </div>
            )}
        </div>
    );
};

export default SentimentBox;
