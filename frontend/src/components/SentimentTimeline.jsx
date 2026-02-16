import React from 'react';

const SentimentTimeline = ({ history }) => {
    const getSentimentEmoji = (sentiment) => {
        switch (sentiment?.toLowerCase()) {
            case 'positive': return '🟢';
            case 'neutral': return '🟡';
            case 'negative': return '🔴';
            default: return '⚪';
        }
    };

    return (
        <div className="card sentiment-timeline-box">
            <h2>Sentiment Timeline</h2>
            <div className="timeline-container">
                {history.length > 0 ? (
                    history.map((sentiment, index) => (
                        <span key={index} className="timeline-item" title={sentiment}>
                            {getSentimentEmoji(sentiment)}
                        </span>
                    ))
                ) : (
                    <span className="placeholder">No history yet</span>
                )}
            </div>
        </div>
    );
};

export default SentimentTimeline;
