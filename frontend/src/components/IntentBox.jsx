import React from 'react';

const IntentBox = ({ intent, confidence }) => {
    const formatConfidence = (score) => {
        if (score === undefined || score === null) return '';
        return `${Math.round(score * 100)}%`;
    };

    return (
        <div className="card intent-box">
            <h2>Detected Intent</h2>
            <div className="intent-value">
                {intent ? intent.replace(/_/g, ' ').toUpperCase() : '---'}
            </div>
            {confidence !== undefined && (
                <div className="confidence-score">
                    Confidence: {formatConfidence(confidence)}
                </div>
            )}
        </div>
    );
};

export default IntentBox;
