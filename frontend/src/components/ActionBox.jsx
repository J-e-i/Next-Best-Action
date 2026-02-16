import React from 'react';

const ActionBox = ({ action }) => {
    return (
        <div className="card action-box">
            <h2>Next Best Action</h2>
            <div className="action-content">
                {action ? <p>{action}</p> : <p className="placeholder">---</p>}
            </div>
        </div>
    );
};

export default ActionBox;
