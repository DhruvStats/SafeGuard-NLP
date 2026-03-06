import React, { useState, useEffect } from 'react';
import axios from 'axios';

function App() {
  const [symptoms, setSymptoms] = useState('');
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  const fetchHistory = async () => {
    try {
      const response = await axios.get('http://localhost:8000/history');
      setHistory(response.data);
    } catch (err) { console.error("DB Fetch Error", err); }
  };

  useEffect(() => { fetchHistory(); }, []);

  const handleAnalyze = async () => {
    if (!symptoms) return;
    setLoading(true);
    try {
      const res = await axios.post('http://localhost:8000/predict', { text: symptoms });
      setResult(res.data);
      fetchHistory();
    } catch (err) { console.error("Analysis Failed", err); }
    setLoading(false);
  };

  const styles = {
    container: { backgroundColor: '#f4f7fe', minHeight: '100vh', padding: '40px 20px', fontFamily: '"Segoe UI", Roboto, Helvetica, Arial, sans-serif' },
    card: { backgroundColor: 'white', padding: '40px', borderRadius: '24px', boxShadow: '0 10px 30px rgba(0,0,0,0.05)', maxWidth: '550px', margin: '0 auto', textAlign: 'center', border: '1px solid #eef2f6' },
    header: { color: '#1e293b', fontWeight: '800', fontSize: '28px', marginBottom: '8px' },
    subtitle: { color: '#64748b', fontSize: '14px', marginBottom: '24px' },
    textarea: { width: '100%', height: '120px', padding: '15px', borderRadius: '16px', border: '2px solid #e2e8f0', marginBottom: '20px', outline: 'none', transition: 'border-color 0.2s', fontSize: '16px' },
    button: { width: '100%', padding: '16px', backgroundColor: '#3b82f6', color: 'white', border: 'none', borderRadius: '16px', cursor: 'pointer', fontWeight: '700', fontSize: '16px', transition: 'all 0.3s', boxShadow: '0 4px 12px rgba(59, 130, 246, 0.3)' },
    resultBox: (severity) => ({ marginTop: '30px', padding: '24px', borderRadius: '20px', backgroundColor: severity === 'High' ? '#fff1f2' : '#f0fdf4', border: `1px solid ${severity === 'High' ? '#fecaca' : '#dcfce7'}`, textAlign: 'left', animation: 'fadeIn 0.5s ease-in' }),
    historySection: { marginTop: '40px', maxWidth: '550px', margin: '40px auto 0' },
    historyItem: { backgroundColor: 'white', padding: '16px', borderRadius: '12px', marginBottom: '12px', display: 'flex', justifyContent: 'space-between', alignItems: 'center', boxShadow: '0 2px 4px rgba(0,0,0,0.02)' }
  };

  return (
    <div style={styles.container}>
      <div style={styles.card}>
        <div style={{ fontSize: '48px', marginBottom: '10px' }}>🏥</div>
        <h1 style={styles.header}>AI Medical Doctor</h1>
        <p style={styles.subtitle}>Enter your symptoms below for an instant AI analysis.</p>
        
        <textarea 
          style={styles.textarea}
          placeholder="e.g., I have a sharp chest pain and feel dizzy..."
          value={symptoms}
          onChange={(e) => setSymptoms(e.target.value)}
        />
        
        <button 
          onClick={handleAnalyze} 
          style={styles.button}
          onMouseOver={(e) => e.target.style.transform = 'translateY(-2px)'}
          onMouseOut={(e) => e.target.style.transform = 'translateY(0)'}
        >
          {loading ? 'Analyzing...' : 'Start Diagnosis'}
        </button>

        {result && (
          <div style={styles.resultBox(result.severity)}>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px' }}>
              <span style={{ fontWeight: 'bold', color: '#1e293b' }}>Diagnosis Result</span>
              <span style={{ padding: '4px 12px', borderRadius: '20px', fontSize: '12px', fontWeight: 'bold', backgroundColor: result.severity === 'High' ? '#ef4444' : '#22c55e', color: 'white' }}>
                {result.severity} Priority
              </span>
            </div>
            <h3 style={{ margin: '0 0 15px 0', color: result.severity === 'High' ? '#991b1b' : '#166534' }}>{result.condition}</h3>
            <div style={{ fontSize: '14px', lineHeight: '1.6', color: '#475569' }}>
              <p>💊 <strong>Recommended:</strong> {result.medicines}</p>
              <p>🕒 <strong>Schedule:</strong> {result.timing} ({result.dosage})</p>
            </div>
          </div>
        )}
      </div>

      <div style={styles.historySection}>
        <h3 style={{ fontSize: '18px', color: '#1e293b', marginBottom: '16px' }}>Recent Patient Logs (Audit)</h3>
        {history.map(item => (
          <div key={item._id} style={styles.historyItem}>
            <div>
              <div style={{ fontWeight: 'bold', color: '#334155' }}>{item.input}</div>
              <div style={{ fontSize: '12px', color: '#94a3b8' }}>{item.prediction}</div>
            </div>
            <div style={{ fontSize: '10px', color: '#cbd5e1', fontWeight: 'bold', textTransform: 'uppercase' }}>Verified</div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;