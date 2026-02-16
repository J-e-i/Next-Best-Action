import React from 'react';

const TranscriptBox = ({ transcript }) => {
    return (
        <div className="card transcript-box">
            <h2>Live Transcript</h2>
            <div className="transcript-content">
                {transcript ? (
                    <p>{transcript}</p>
                ) : (
                    <p className="placeholder">Waiting for conversation...</p>
                )}
            </div>
        </div>
    );
};

export default TranscriptBox;
