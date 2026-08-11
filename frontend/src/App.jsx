import React, { useState, useEffect } from 'react';
import './index.css';

const API_BASE_URL = 'https://studentpredication.onrender.com';;
const HISTORY_STORAGE_KEY = 'student_marks_prediction_history';

export default function App() {
  // Form Input States
  const [studentName, setStudentName] = useState('');
  const [hoursStudied, setHoursStudied] = useState('');
  const [previousScores, setPreviousScores] = useState('');
  const [extracurricularActivities, setExtracurricularActivities] = useState('Yes');
  const [sleepHours, setSleepHours] = useState('');
  const [sampleQuestionPapers, setSampleQuestionPapers] = useState('');

  // UI & Validation States
  const [fieldErrors, setFieldErrors] = useState({});
  const [apiError, setApiError] = useState(null);
  const [loading, setLoading] = useState(false);
  const [healthStatus, setHealthStatus] = useState({ online: false, modelLoaded: false });

  // Current Active Prediction Output
  const [currentPrediction, setCurrentPrediction] = useState(null);

  // LocalStorage Prediction History State
  const [history, setHistory] = useState([]);

  // Load history from localStorage and check backend health on initial render
  useEffect(() => {
    checkBackendHealth();
    loadPredictionHistory();
  }, []);

  const checkBackendHealth = async () => {
    try {
      const res = await fetch(`${API_BASE_URL}/health`);
      if (res.ok) {
        const data = await res.json();
        setHealthStatus({ online: true, modelLoaded: data.model_loaded });
      } else {
        setHealthStatus({ online: false, modelLoaded: false });
      }
    } catch (err) {
      setHealthStatus({ online: false, modelLoaded: false });
    }
  };

  const loadPredictionHistory = () => {
    try {
      const saved = localStorage.getItem(HISTORY_STORAGE_KEY);
      if (saved) {
        setHistory(JSON.parse(saved));
      }
    } catch (err) {
      console.error('Failed to load history from localStorage:', err);
    }
  };

  const savePredictionToHistory = (newRecord) => {
    try {
      const updatedHistory = [newRecord, ...history];
      setHistory(updatedHistory);
      localStorage.setItem(HISTORY_STORAGE_KEY, JSON.stringify(updatedHistory));
    } catch (err) {
      console.error('Failed to save prediction history:', err);
    }
  };

  // Frontend Pre-flight Validation
  const validateForm = () => {
    const errors = {};

    if (!studentName || !studentName.trim()) {
      errors.studentName = 'Student name is required.';
    }

    const hours = parseFloat(hoursStudied);
    if (isNaN(hours) || hours < 1.0 || hours > 10.0) {
      errors.hoursStudied = 'Study hours must be a number between 1.0 and 10.0 hours.';
    }

    const prevScore = parseFloat(previousScores);
    if (isNaN(prevScore) || prevScore < 0.0 || prevScore > 100.0) {
      errors.previousScores = 'Previous score must be a number between 0.0% and 100.0%.';
    }

    if (!['Yes', 'No'].includes(extracurricularActivities)) {
      errors.extracurricularActivities = 'Select a valid option ("Yes" or "No").';
    }

    const sleep = parseFloat(sleepHours);
    if (isNaN(sleep) || sleep < 1.0 || sleep > 12.0) {
      errors.sleepHours = 'Sleep hours must be a number between 1.0 and 12.0 hours.';
    }

    const papers = parseInt(sampleQuestionPapers, 10);
    if (isNaN(papers) || papers < 0 || papers > 50) {
      errors.sampleQuestionPapers = 'Sample question papers must be an integer between 0 and 50.';
    }

    setFieldErrors(errors);
    return Object.keys(errors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setApiError(null);

    // Validate inputs locally before API call
    if (!validateForm()) {
      return;
    }

    setLoading(true);

    const payload = {
      hours_studied: parseFloat(hoursStudied),
      previous_scores: parseFloat(previousScores),
      extracurricular_activities: extracurricularActivities,
      sleep_hours: parseFloat(sleepHours),
      sample_question_papers_practiced: parseInt(sampleQuestionPapers, 10)
    };

    try {
      const response = await fetch(`${API_BASE_URL}/predict`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(payload)
      });

      if (!response.ok) {
        if (response.status === 422) {
          throw new Error('Validation error: The prediction request contains invalid feature data.');
        } else if (response.status === 503) {
          throw new Error('Server service unavailable: The model pipeline is not loaded.');
        } else {
          throw new Error(`Server error (${response.status}): Failed to calculate marks prediction.`);
        }
      }

      const data = await response.json();
      const predictedMarksVal = data.predicted_marks;

      const now = new Date();
      const dateStr = now.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
      const timeStr = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });

      const newRecord = {
        id: Date.now(),
        studentName: studentName.trim(),
        date: dateStr,
        time: timeStr,
        predictedMarks: predictedMarksVal,
        inputSummary: {
          hoursStudied: payload.hours_studied,
          previousScores: payload.previous_scores,
          extracurricularActivities: payload.extracurricular_activities,
          sleepHours: payload.sleep_hours,
          sampleQuestionPapers: payload.sample_question_papers_practiced
        }
      };

      setCurrentPrediction(newRecord);
      savePredictionToHistory(newRecord);
      setHealthStatus({ online: true, modelLoaded: true });
    } catch (err) {
      if (err.name === 'TypeError' || err.message.includes('fetch')) {
        setApiError('Unable to connect to the prediction server. Please make sure the backend is running at https://studentpredication.onrender.com.');
        setHealthStatus({ online: false, modelLoaded: false });
      } else {
        setApiError(err.message);
      }
    } finally {
      setLoading(false);
    }
  };

  const handleResetForm = () => {
    setStudentName('');
    setHoursStudied('');
    setPreviousScores('');
    setExtracurricularActivities('Yes');
    setSleepHours('');
    setSampleQuestionPapers('');
    setFieldErrors({});
    setApiError(null);
    setCurrentPrediction(null);
  };

  const handleClearHistory = () => {
    if (window.confirm('Are you sure you want to clear all prediction history?')) {
      setHistory([]);
      localStorage.removeItem(HISTORY_STORAGE_KEY);
    }
  };

  const getPerformanceLabel = (marks) => {
    if (marks >= 85.0) return { label: 'Excellent Performance', class: 'perf-excellent' };
    if (marks >= 70.0) return { label: 'Good Performance', class: 'perf-good' };
    if (marks >= 50.0) return { label: 'Average Performance', class: 'perf-average' };
    return { label: 'Needs Improvement', class: 'perf-poor' };
  };

  return (
    <div>
      {/* Top Academic Header */}
      <header className="app-header">
        <div className="header-content">
          <div className="header-title-group">
            <h1>Student Marks Prediction</h1>
            <p>Predict student academic performance using machine learning regression</p>
          </div>
          <div className={`api-badge ${healthStatus.online ? 'online' : 'offline'}`}>
            <span className="dot"></span>
            <span>{healthStatus.online ? 'API Online' : 'API Offline'}</span>
          </div>
        </div>
      </header>

      <main className="container">
        {/* API Global Connection Error Alert */}
        {apiError && (
          <div className="alert-box alert-danger" id="api-error-alert">
            <span>⚠️</span>
            <div>{apiError}</div>
          </div>
        )}

        {/* Main 2-Column Dashboard Grid */}
        <div className="main-grid">
          {/* Left Column: Student Prediction Form */}
          <section className="academic-card">
            <div className="card-header">
              <h2 className="card-title">Student Information & Inputs</h2>
            </div>

            <form onSubmit={handleSubmit} noValidate>
              {/* Student Name */}
              <div className="form-section-title">Student Identification</div>
              <div className="form-group">
                <div className="label-row">
                  <label className="form-label" htmlFor="studentNameInput">Student Name</label>
                  <span className="unit-label">Required</span>
                </div>
                <input
                  id="studentNameInput"
                  type="text"
                  className={`input-control ${fieldErrors.studentName ? 'has-error' : ''}`}
                  placeholder="Enter student name (e.g. Sai)"
                  value={studentName}
                  onChange={(e) => {
                    setStudentName(e.target.value);
                    if (fieldErrors.studentName) setFieldErrors(prev => ({ ...prev, studentName: null }));
                  }}
                />
                {fieldErrors.studentName && (
                  <div className="field-error-text" id="err-studentName">{fieldErrors.studentName}</div>
                )}
              </div>

              {/* Academic & Behavioral Model Inputs */}
              <div className="form-section-title">Academic & Behavioral Metrics</div>

              {/* Study Hours */}
              <div className="form-group">
                <div className="label-row">
                  <label className="form-label" htmlFor="hoursStudiedInput">Study Hours</label>
                  <span className="unit-label">Hours per day (1.0 - 10.0)</span>
                </div>
                <input
                  id="hoursStudiedInput"
                  type="number"
                  step="0.1"
                  className={`input-control ${fieldErrors.hoursStudied ? 'has-error' : ''}`}
                  placeholder="e.g. 6.5"
                  value={hoursStudied}
                  onChange={(e) => {
                    setHoursStudied(e.target.value);
                    if (fieldErrors.hoursStudied) setFieldErrors(prev => ({ ...prev, hoursStudied: null }));
                  }}
                />
                {fieldErrors.hoursStudied && (
                  <div className="field-error-text" id="err-hoursStudied">{fieldErrors.hoursStudied}</div>
                )}
              </div>

              {/* Previous Scores */}
              <div className="form-group">
                <div className="label-row">
                  <label className="form-label" htmlFor="previousScoresInput">Previous Marks</label>
                  <span className="unit-label">Percentage (0 - 100%)</span>
                </div>
                <input
                  id="previousScoresInput"
                  type="number"
                  step="0.5"
                  className={`input-control ${fieldErrors.previousScores ? 'has-error' : ''}`}
                  placeholder="e.g. 72"
                  value={previousScores}
                  onChange={(e) => {
                    setPreviousScores(e.target.value);
                    if (fieldErrors.previousScores) setFieldErrors(prev => ({ ...prev, previousScores: null }));
                  }}
                />
                {fieldErrors.previousScores && (
                  <div className="field-error-text" id="err-previousScores">{fieldErrors.previousScores}</div>
                )}
              </div>

              {/* Extracurricular Activities */}
              <div className="form-group">
                <div className="label-row">
                  <label className="form-label" htmlFor="extracurricularSelect">Extracurricular Activities</label>
                  <span className="unit-label">Participation</span>
                </div>
                <select
                  id="extracurricularSelect"
                  className={`input-control ${fieldErrors.extracurricularActivities ? 'has-error' : ''}`}
                  value={extracurricularActivities}
                  onChange={(e) => setExtracurricularActivities(e.target.value)}
                >
                  <option value="Yes">Yes</option>
                  <option value="No">No</option>
                </select>
                {fieldErrors.extracurricularActivities && (
                  <div className="field-error-text" id="err-extracurricular">{fieldErrors.extracurricularActivities}</div>
                )}
              </div>

              {/* Sleep Hours */}
              <div className="form-group">
                <div className="label-row">
                  <label className="form-label" htmlFor="sleepHoursInput">Sleep Hours</label>
                  <span className="unit-label">Hours per day (1.0 - 12.0)</span>
                </div>
                <input
                  id="sleepHoursInput"
                  type="number"
                  step="0.5"
                  className={`input-control ${fieldErrors.sleepHours ? 'has-error' : ''}`}
                  placeholder="e.g. 7.0"
                  value={sleepHours}
                  onChange={(e) => {
                    setSleepHours(e.target.value);
                    if (fieldErrors.sleepHours) setFieldErrors(prev => ({ ...prev, sleepHours: null }));
                  }}
                />
                {fieldErrors.sleepHours && (
                  <div className="field-error-text" id="err-sleepHours">{fieldErrors.sleepHours}</div>
                )}
              </div>

              {/* Sample Question Papers */}
              <div className="form-group">
                <div className="label-row">
                  <label className="form-label" htmlFor="samplePapersInput">Sample Papers Practiced</label>
                  <span className="unit-label">Count (0 - 50)</span>
                </div>
                <input
                  id="samplePapersInput"
                  type="number"
                  className={`input-control ${fieldErrors.sampleQuestionPapers ? 'has-error' : ''}`}
                  placeholder="e.g. 5"
                  value={sampleQuestionPapers}
                  onChange={(e) => {
                    setSampleQuestionPapers(e.target.value);
                    if (fieldErrors.sampleQuestionPapers) setFieldErrors(prev => ({ ...prev, sampleQuestionPapers: null }));
                  }}
                />
                {fieldErrors.sampleQuestionPapers && (
                  <div className="field-error-text" id="err-samplePapers">{fieldErrors.sampleQuestionPapers}</div>
                )}
              </div>

              {/* Form Buttons */}
              <div className="form-actions">
                <button
                  type="submit"
                  id="predictBtn"
                  className="btn btn-primary"
                  disabled={loading}
                >
                  {loading ? 'Predicting...' : 'Predict Marks'}
                </button>
                <button
                  type="button"
                  id="resetBtn"
                  className="btn btn-outline"
                  onClick={handleResetForm}
                >
                  Reset
                </button>
              </div>
            </form>
          </section>

          {/* Right Column: Prediction Result Section */}
          <section className="academic-card">
            <div className="card-header">
              <h2 className="card-title">Prediction Result</h2>
            </div>

            {!currentPrediction ? (
              <div className="result-placeholder">
                <div className="placeholder-icon">📋</div>
                <p>Fill out the student details and click <strong>"Predict Marks"</strong> to view the estimated score.</p>
              </div>
            ) : (
              <div>
                <div className="score-card-box">
                  <div className="student-name-heading">
                    Student: {currentPrediction.studentName}
                  </div>
                  <div className="score-main-value" id="predictedMarksValue">
                    {currentPrediction.predictedMarks.toFixed(2)}
                  </div>
                  <div className="score-max-value">Predicted Marks / 100</div>

                  <div className={`performance-pill ${getPerformanceLabel(currentPrediction.predictedMarks).class}`}>
                    {getPerformanceLabel(currentPrediction.predictedMarks).label}
                  </div>
                </div>

                <div className="form-section-title">Input Feature Summary</div>
                <table className="summary-table">
                  <tbody>
                    <tr>
                      <td className="summary-label">Study Hours:</td>
                      <td className="summary-value">{currentPrediction.inputSummary.hoursStudied} hrs/day</td>
                    </tr>
                    <tr>
                      <td className="summary-label">Previous Marks:</td>
                      <td className="summary-value">{currentPrediction.inputSummary.previousScores}%</td>
                    </tr>
                    <tr>
                      <td className="summary-label">Extracurriculars:</td>
                      <td className="summary-value">{currentPrediction.inputSummary.extracurricularActivities}</td>
                    </tr>
                    <tr>
                      <td className="summary-label">Sleep Hours:</td>
                      <td className="summary-value">{currentPrediction.inputSummary.sleepHours} hrs/day</td>
                    </tr>
                    <tr>
                      <td className="summary-label">Sample Papers:</td>
                      <td className="summary-value">{currentPrediction.inputSummary.sampleQuestionPapers}</td>
                    </tr>
                  </tbody>
                </table>
              </div>
            )}
          </section>
        </div>

        {/* Prediction History Section */}
        <section className="academic-card history-section">
          <div className="history-header">
            <h2 className="card-title">Prediction History</h2>
            {history.length > 0 && (
              <button
                type="button"
                id="clearHistoryBtn"
                className="btn btn-danger-outline"
                onClick={handleClearHistory}
              >
                Clear History
              </button>
            )}
          </div>

          {history.length === 0 ? (
            <div className="empty-state" id="emptyHistoryMsg">
              <div className="empty-state-icon">📂</div>
              <p>No prediction history yet.</p>
              <p style={{ fontSize: '0.85rem', marginTop: '0.25rem' }}>
                Make your first prediction to see it listed here.
              </p>
            </div>
          ) : (
            <div className="table-responsive">
              <table className="academic-table" id="historyTable">
                <thead>
                  <tr>
                    <th>Student Name</th>
                    <th>Date</th>
                    <th>Time</th>
                    <th>Predicted Marks</th>
                    <th>Key Inputs Summary</th>
                  </tr>
                </thead>
                <tbody>
                  {history.map((record) => (
                    <tr key={record.id}>
                      <td style={{ fontWeight: 600 }}>{record.studentName}</td>
                      <td>{record.date}</td>
                      <td>{record.time}</td>
                      <td>
                        <span className="badge-score">
                          {record.predictedMarks.toFixed(2)} / 100
                        </span>
                      </td>
                      <td style={{ fontSize: '0.85rem', color: '#475569' }}>
                        {record.inputSummary.hoursStudied}h study | {record.inputSummary.previousScores}% prev score | {record.inputSummary.extracurricularActivities} extra
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </section>
      </main>
    </div>
  );
}
