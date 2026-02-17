import { useState, useEffect } from 'react';
import './styles/dashboard.css';
import TranscriptBox from './components/TranscriptBox';
import SentimentBox from './components/SentimentBox';
import IntentBox from './components/IntentBox';
import ActionBox from './components/ActionBox';
import RiskAlert from './components/RiskAlert';
import SuggestedResponseBox from './components/SuggestedResponseBox';
import SentimentTimeline from './components/SentimentTimeline';
import { fetchAnalysis } from './api/api';
import { mockAnalysisData } from './mock/mockData';

function App() {
  const [transcript, setTranscript] = useState('');
  const [sentiment, setSentiment] = useState('');
  const [intent, setIntent] = useState('');
  const [action, setAction] = useState('');
  const [sentimentConfidence, setSentimentConfidence] = useState(null);
  const [intentConfidence, setIntentConfidence] = useState(null);
  const [riskLevel, setRiskLevel] = useState('');
  const [suggestedResponse, setSuggestedResponse] = useState('');
  const [sentimentHistory, setSentimentHistory] = useState([]);
  const [isMonitoring, setIsMonitoring] = useState(false);

  const handleStartMonitoring = () => {
    setIsMonitoring(true);
    setTranscript('Listening...');
  };

  // Poll backend every 2 seconds when monitoring is active
  useEffect(() => {
    let intervalId;

    if (isMonitoring) {
      intervalId = setInterval(async () => {
        try {
          const data = await fetchAnalysis();
          if (data) {
            updateDashboard(data);
          }
        } catch (e) {
          console.error("Polling error:", e);
        }
      }, 2000);
    }

    return () => clearInterval(intervalId);
  }, [isMonitoring]);

  const updateDashboard = (data) => {
    setTranscript(data.transcript);
    setSentiment(data.sentiment);
    setIntent(data.intent);
    setAction(data.action);
    setSentimentConfidence(data.sentiment_confidence);
    setIntentConfidence(data.intent_confidence);
    setRiskLevel(data.risk_level);
    setSuggestedResponse(data.suggested_response);

    // Update history (keep last 5)
    setSentimentHistory(prev => {
      const newHistory = [...prev, data.sentiment];
      return newHistory.slice(-5);
    });
  };

  return (
    <div className="dashboard-container">
      <RiskAlert riskLevel={riskLevel} sentiment={sentiment} />

      <header className="dashboard-header">
        <h1>AI Call Intelligence Monitor</h1>
        <button
          className="start-btn"
          onClick={handleStartMonitoring}
          disabled={isMonitoring}
        >
          {isMonitoring ? 'Monitoring Active' : 'Start Monitoring'}
        </button>
      </header>

      <div className="dashboard-grid">
        <TranscriptBox transcript={transcript} />

        <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
          <SentimentBox sentiment={sentiment} confidence={sentimentConfidence} />
          <IntentBox intent={intent} confidence={intentConfidence} />
          <SentimentTimeline history={sentimentHistory} />
        </div>

        <ActionBox action={action} />
        <SuggestedResponseBox response={suggestedResponse} />
      </div>
    </div>
  );
}

export default App;
