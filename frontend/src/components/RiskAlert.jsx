import React from 'react';

const RiskAlert = ({ riskLevel, sentiment }) => {
    if (riskLevel === 'high' && sentiment === 'negative') {
        return (
            <div className="risk-alert">
                🚨 HIGH CHURN RISK DETECTED
            </div>
        );
    }
    return null;
};

export default RiskAlert;
