# 🚀 Student Marks Prediction — Full-Stack ML Application

An end-to-end Machine Learning web application that predicts a student's final exam marks (`Performance Index`) based on academic habits and behavioral indicators. Built with **Scikit-Learn**, **FastAPI**, and **React + Vite**.

---

## 📌 Project Overview & Objectives

- **Problem Type**: Supervised Continuous **Regression** (predicting a continuous numeric mark from 10.0 to 100.0).
- **Target Audience**: B.Tech / College viva project designed for high explainability, zero data leakage, and live interactivity.
- **Key Architecture**:
  - **Machine Learning Pipeline**: Trained on 10,000 student records comparing 4 algorithms.
  - **Backend API**: High-performance FastAPI server exposing validated inference endpoints.
  - **Frontend UI**: Responsive React/Vite glassmorphism dashboard.

---

## 📊 Dataset & Features

Sourced from the standard **Kaggle Student Performance Dataset** (10,000 student records, 0 missing values).

| Feature Name | Description | Type | Valid Range / Values |
| :--- | :--- | :--- | :--- |
| `Hours Studied` | Daily hours spent studying | Numeric | 1.0 – 10.0 hrs/day |
| `Previous Scores` | Score percentage achieved in previous exam | Numeric | 0.0 – 100.0% |
| `Extracurricular Activities` | Participation in extracurricular activities | Categorical | `"Yes"` / `"No"` |
| `Sleep Hours` | Average daily sleep hours | Numeric | 1.0 – 12.0 hrs/day |
| `Sample Question Papers Practiced` | Count of practice question papers completed | Numeric | 0 – 50 papers |
| **`Performance Index` (Target)** | Final predicted student marks score | Numeric (Target) | 10.0 – 100.0 Marks |

---

## ⚙️ Data Preprocessing & Pipeline

1. **Data Cleaning**: Validated dtypes, verified 0 null values, and handled duplicates.
2. **Feature Engineering & Transformation**:
   - `ColumnTransformer` applying `StandardScaler()` to numeric features (`Hours Studied`, `Previous Scores`, `Sleep Hours`, `Sample Question Papers Practiced`).
   - `OneHotEncoder(drop='first')` for `Extracurricular Activities` (`"Yes"` $\rightarrow$ 1, `"No"` $\rightarrow$ 0).
3. **Data Leakage Prevention**: Encapsulated all preprocessing transformers and the regression estimator into a single scikit-learn `Pipeline`. All scaling parameters are fitted solely on `X_train`.
4. **Reproducible Split**: 80% Train set (8,000 rows) / 20% Test set (2,000 rows) with fixed `random_state=42`.

---

## 📈 Exploratory Data Analysis (EDA) Highlights

- **`Previous Scores` Correlation**: Displays a strong linear correlation ($r \approx 0.92$) with final student marks.
- **`Hours Studied` Impact**: Strong positive correlation ($r \approx 0.37$), showing steady mark gains per additional study hour.
- **EDA Artifacts**: Saved in `outputs/`:
  - `student_marks_distribution.png` — Target histogram & KDE
  - `correlation_heatmap.png` — Feature correlation matrix
  - `hours_vs_marks.png` — Scatter trend of study hours vs marks
  - `model_comparison.png` — Benchmark metrics comparison
  - `actual_vs_predicted.png` — Residual fit plot

---

## 🏆 Model Benchmarking & Selection

We benchmarked 4 distinct regression models on identical 80/20 train/test splits:

| Model | Train MAE | Train $R^2$ | Test MAE | Test MSE | Test RMSE | Test $R^2$ | Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Linear Regression** | **1.5752** | **0.9893** | **1.5701** | **3.8915** | **1.9727** | **0.9895** | 🏆 **SELECTED WINNER** |
| **Random Forest Regressor** | 0.7261 | 0.9976 | 1.7774 | 4.9208 | 2.2183 | 0.9868 | Slight Overfitting |
| **KNN Regressor ($k=5$)** | 1.9123 | 0.9846 | 2.3273 | 8.3109 | 2.8829 | 0.9776 | Baseline |
| **Decision Tree Regressor** | 2.3927 | 0.9761 | 2.4154 | 8.9940 | 2.9990 | 0.9758 | Baseline |

### Why Linear Regression won:
- **Highest Accuracy**: Lowest Test RMSE (**1.9727 marks**) and highest $R^2$ (**0.9895**).
- **Zero Overfitting**: Train MAE (1.5752) matches Test MAE (1.5701) almost perfectly.
- **Saved Pipeline**: Exported using `joblib` to `models/student_marks_model.joblib`.

---

## 🛠️ Backend API Specifications (FastAPI)

- **Base URL**: `http://127.0.0.1:8000`
- **Interactive Swagger Docs**: `http://127.0.0.1:8000/docs`

### Endpoints

#### 1. `GET /health`
- **Response**:
  ```json
  {
    "status": "healthy",
    "model_loaded": true
  }
  ```

#### 2. `POST /predict`
- **Request Payload**:
  ```json
  {
    "hours_studied": 8.0,
    "previous_scores": 88.0,
    "extracurricular_activities": "Yes",
    "sleep_hours": 7.5,
    "sample_question_papers_practiced": 6
  }
  ```
- **Response**:
  ```json
  {
    "predicted_marks": 87.87,
    "status": "success",
    "message": "Prediction generated successfully"
  }
  ```
- **Validation**: Rejects invalid ranges (e.g. negative study hours) with HTTP `422 Unprocessable Entity`.

---

## 🖥️ Frontend Dashboard (React + Vite)

- Clean glassmorphism dark theme with real-time range sliders, numeric steppers, and segmented toggles.
- Live API integration with `http://127.0.0.1:8000/predict`.
- Dynamic status badge checking backend availability (`/health`).
- Error state banners for backend-offline or validation failures.

---

## ⚡ Setup & Run Instructions

### Prerequisites
- Python 3.10+
- Node.js 18+

### 1. Clone & Install Backend Dependencies
```bash
pip install -r requirements.txt
```

### 2. Train Model Pipeline & Generate EDA Artifacts
```bash
python train_model.py
```

### 3. Run FastAPI Backend Server
```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

### 4. Run Automated Backend Tests
```bash
pytest backend/test_main.py
```

### 5. Install & Run React Frontend
```bash
cd frontend
npm install
npm run dev
```
Open your browser at `http://127.0.0.1:5173` to test the application!

---

## 📁 Project Directory Structure

```
student-marks-prediction/
├── backend/
│   ├── __init__.py
│   ├── main.py             # FastAPI app routes & CORS
│   ├── model_service.py    # Singleton joblib model loader & predictor
│   ├── schemas.py          # Pydantic input validation & response schemas
│   └── test_main.py        # Pytest automated test suite
├── data/
│   └── dataset.csv         # 10,000 row Student Performance dataset
├── frontend/
│   ├── src/
│   │   ├── App.jsx         # React Dashboard component
│   │   ├── index.css       # Custom Glassmorphism CSS styles
│   │   └── main.jsx        # React entrypoint
│   └── package.json
├── models/
│   └── student_marks_model.joblib # Saved sklearn pipeline
├── outputs/
│   ├── actual_vs_predicted.png
│   ├── correlation_heatmap.png
│   ├── hours_vs_marks.png
│   ├── model_comparison.png
│   └── student_marks_distribution.png
├── train_model.py          # End-to-end training & evaluation pipeline
├── requirements.txt        # Python dependency manifest
├── README.md               # Technical project documentation
├── VIVA_NOTES.md           # High-yield Viva Q&A guide
└── AGENTS.md               # Project guardrails & system prompt
```

---

## ⚠️ Honest Limitations & Scope

- **Linear Assumption**: Assumes a predominantly linear relationship between student inputs and exam marks. Extreme non-linear edge cases may require polynomial feature extension.
- **Dataset Bounds**: Optimized for students studying between 1 and 10 hours daily. Extreme inputs outside this range are clipped between 0.0 and 100.0 marks.
