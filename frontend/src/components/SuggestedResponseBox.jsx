import React from 'react';

const SuggestedResponseBox = ({ response }) => {
    return (
        <div className="card suggested-response-box">
            <h2>Suggested Response</h2>
            <div className="response-content">
                {response ? (
                    <p>"{response}"</p>
                ) : (
                    <p className="placeholder">---</p>
                )}
            </div>
        </div>
    );
};

export default SuggestedResponseBox;
