<div align="center">

# Student Marks Prediction

### End-to-End Machine Learning Web Application

Predicting student academic performance using machine learning, validated REST APIs and an interactive web interface.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white)
![Render](https://img.shields.io/badge/Render-000000?style=flat-square&logo=render&logoColor=white)

[**Live Application**](https://studentpredication-1.onrender.com/) · [Model Evaluation](#model-evaluation) · [API Reference](#api-reference) · [Installation](#installation)

</div>

---

## Project Overview

Student Marks Prediction is a full-stack machine learning application that estimates a student's academic performance based on study habits, previous examination scores and behavioral factors.

The project demonstrates a complete machine learning lifecycle, from data preprocessing and exploratory analysis to model evaluation, REST API development and web deployment.

### Project Summary

| Parameter | Details |
|---|---|
| Machine Learning Type | Supervised Learning |
| Problem Type | Regression |
| Dataset Size | 10,000 records |
| Input Features | 5 |
| Models Evaluated | 4 |
| Selected Model | Linear Regression |
| Test R² Score | 0.9895 |
| Test MAE | 1.5701 marks |
| Test RMSE | 1.9727 marks |
| Deployment | Render |

## Live Application

**Application URL:**  
https://studentpredication-1.onrender.com/

The application provides an interactive interface for entering academic parameters and generating predicted marks.

> The first request may take longer if the hosted service has been inactive.

## Key Features

- Interactive student performance prediction
- End-to-end machine learning pipeline
- Comparison of four regression algorithms
- Automated data preprocessing
- REST API with input validation
- Interactive Swagger documentation
- Responsive React dashboard
- Backend availability monitoring
- Error handling and validation feedback
- Saved model for reusable inference
- Exploratory data analysis visualizations
- Automated backend test suite

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Machine learning and backend development |
| Pandas | Data manipulation |
| NumPy | Numerical processing |
| Scikit-Learn | Model training and evaluation |
| Matplotlib | Data visualization |
| Joblib | Model serialization |
| FastAPI | REST API development |
| Pydantic | Input validation |
| Uvicorn | ASGI application server |
| React | Frontend development |
| Vite | Frontend tooling |
| CSS | Responsive interface styling |
| Pytest | Backend testing |
| Render | Cloud hosting |

## System Architecture

```mermaid
flowchart TD
    A[Student Inputs] --> B[React Frontend]
    B --> C[FastAPI REST API]
    C --> D[Pydantic Input Validation]
    D --> E[Saved Scikit-Learn Pipeline]
    E --> F[Feature Transformation]
    F --> G[Linear Regression Model]
    G --> H[Predicted Marks]
    H --> B
```

## Machine Learning Workflow

```mermaid
flowchart TD
    A[Student Performance Dataset] --> B[Data Cleaning]
    B --> C[Exploratory Data Analysis]
    C --> D[Train-Test Split]
    D --> E[Feature Preprocessing]
    E --> F[Train Regression Models]
    F --> G[Evaluate Model Performance]
    G --> H[Select Linear Regression]
    H --> I[Save Model Pipeline]
    I --> J[FastAPI Integration]
    J --> K[React Application]
    K --> L[Cloud Deployment]
```

## Dataset

The project uses the Student Performance dataset sourced from Kaggle.

The supplied dataset contains 10,000 student records with five input features and one continuous target variable.

### Input Features

| Feature | Description | Accepted Input |
|---|---|---|
| Hours Studied | Daily study duration | 1–10 hours |
| Previous Scores | Previous examination score | 0–100 |
| Extracurricular Activities | Participation in activities | Yes / No |
| Sleep Hours | Average daily sleep duration | 1–12 hours |
| Sample Question Papers Practiced | Number of practice papers | 0–50 |

### Target Variable

`Performance Index`

A continuous numerical indicator representing academic performance.

The API accepts the input ranges listed above. These ranges should not be interpreted as the observed minimum and maximum values of the training dataset.

## Exploratory Data Analysis

Exploratory Data Analysis was performed to understand feature distributions, relationships and their association with student performance.

### Student Marks Distribution

![Student Marks Distribution](outputs/student_marks_distribution.png)

### Feature Correlation Analysis

![Correlation Heatmap](outputs/correlation_heatmap.png)

### Study Hours vs Performance

![Study Hours vs Performance](outputs/hours_vs_marks.png)

The supplied analysis indicates that:

- Previous examination scores have a strong positive correlation with the target variable.
- Study hours are positively associated with academic performance.
- Correlation alone does not establish a causal relationship.

## Data Preprocessing

The preprocessing pipeline includes:

1. Data type validation
2. Missing value inspection
3. Duplicate inspection
4. Numerical feature standardization
5. Categorical feature encoding
6. Training and testing data separation

### Feature Transformation

- `StandardScaler` for numerical features.
- `OneHotEncoder` for extracurricular activity data.
- `ColumnTransformer` for combining feature transformations.
- Scikit-Learn `Pipeline` for consistent preprocessing and prediction.

The transformations are fitted on training data to reduce preprocessing-related data leakage.

### Dataset Split

| Dataset | Percentage | Records |
|---|---:|---:|
| Training | 80% | 8,000 |
| Testing | 20% | 2,000 |

A fixed `random_state=42` is used for reproducibility.

## Model Evaluation

Four regression algorithms were evaluated using the same train-test split.

| Model | Train MAE | Train R² | Test MAE | Test MSE | Test RMSE | Test R² |
|---|---:|---:|---:|---:|---:|---:|
| **Linear Regression** | **1.5752** | **0.9893** | **1.5701** | **3.8915** | **1.9727** | **0.9895** |
| Random Forest | 0.7261 | 0.9976 | 1.7774 | 4.9208 | 2.2183 | 0.9868 |
| K-Nearest Neighbors | 1.9123 | 0.9846 | 2.3273 | 8.3109 | 2.8829 | 0.9776 |
| Decision Tree | 2.3927 | 0.9761 | 2.4154 | 8.9940 | 2.9990 | 0.9758 |

### Model Performance Comparison

![Model Comparison](outputs/model_comparison.png)

### Actual vs Predicted Marks

![Actual vs Predicted](outputs/actual_vs_predicted.png)

## Selected Model: Linear Regression

Linear Regression was selected because it achieved the best reported performance on the evaluated test split.

| Evaluation Metric | Result |
|---|---:|
| R² Score | 0.9895 |
| Mean Absolute Error | 1.5701 |
| Mean Squared Error | 3.8915 |
| Root Mean Squared Error | 1.9727 |

### Why Linear Regression?

- Lowest reported test prediction error.
- Highest reported test R² among the evaluated models.
- Similar training and testing errors.
- Computationally efficient inference.
- Easy interpretation and explainability.
- Suitable for lightweight web deployment.

An R² score of 0.9895 indicates that the model explains approximately 98.95% of the target variance on the evaluated test dataset. It does not mean 98.95% prediction accuracy.

The trained preprocessing and regression pipeline is serialized using Joblib.

```text
models/student_marks_model.joblib
```

## API Reference

The backend is implemented using FastAPI.

### Local API URLs

| Resource | URL |
|---|---|
| Backend | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |
| Prediction | http://127.0.0.1:8000/predict |

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check backend and model status |
| POST | `/predict` | Generate a student marks prediction |
| GET | `/docs` | Interactive API documentation |

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### Student Performance Prediction

```http
POST /predict
```

Example request:

```json
{
  "hours_studied": 8.0,
  "previous_scores": 88.0,
  "extracurricular_activities": "Yes",
  "sleep_hours": 7.5,
  "sample_question_papers_practiced": 6
}
```

Example response:

```json
{
  "predicted_marks": 87.87,
  "status": "success",
  "message": "Prediction generated successfully"
}
```

The response shown is an illustrative example.

### API Validation

Input validation is handled using Pydantic schemas.

Invalid input values return an HTTP `422 Unprocessable Entity` response.

## Frontend Application

The frontend is built using React and Vite, providing a responsive and interactive interface for model inference.

### Interface Capabilities

- Interactive numerical input controls
- Range sliders and segmented toggles
- Predicted performance display
- Backend connectivity indicator
- API validation feedback
- Responsive desktop and mobile layouts
- Dark-themed glassmorphism interface

The frontend communicates with the FastAPI prediction service through HTTP requests.

## Project Structure

```text
student-marks-prediction/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── model_service.py
│   ├── schemas.py
│   └── test_main.py
│
├── data/
│   └── dataset.csv
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   └── package.json
│
├── models/
│   └── student_marks_model.joblib
│
├── outputs/
│   ├── actual_vs_predicted.png
│   ├── correlation_heatmap.png
│   ├── hours_vs_marks.png
│   ├── model_comparison.png
│   └── student_marks_distribution.png
│
├── train_model.py
├── requirements.txt
├── VIVA_NOTES.md
├── AGENTS.md
└── README.md
```

## Installation

### Prerequisites

- Python 3.10+
- Node.js 18+
- npm
- Git

Download or clone this repository and open the project folder.

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Train the Model

```bash
python train_model.py
```

This generates the trained model pipeline and evaluation artifacts.

### Step 3: Start the Backend

```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

### Step 4: Start the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the application:

```text
http://127.0.0.1:5173
```

## Testing

The project includes automated backend tests using Pytest.

```bash
pytest backend/test_main.py -v
```

The test suite can be used to verify the health endpoint, prediction behavior and API input handling.

## Deployment

The application is hosted on Render.

**Live Application:**  
https://studentpredication-1.onrender.com/

The deployment demonstrates integration of a trained machine learning pipeline, an API service and an interactive web frontend.

## Engineering Practices

- Modular backend architecture
- Separation of frontend and backend responsibilities
- Reproducible model training
- Type-validated API requests
- Consistent preprocessing during inference
- Serialized model artifacts
- Automated backend testing
- Structured project documentation

## Limitations

- Predictions depend on the quality and representativeness of the training dataset.
- The model assumes a predominantly linear relationship between features and academic performance.
- Performance may vary for students outside the training data distribution.
- The model does not account for every personal, environmental or educational factor.
- Evaluation metrics are based on a single reported train-test split and do not guarantee future performance.
- Predictions are estimates and should not be used as the sole basis for academic decisions.

## Future Roadmap

- [ ] Cross-validation and hyperparameter optimization
- [ ] Prediction confidence intervals
- [ ] SHAP-based model explainability
- [ ] Historical prediction tracking
- [ ] Downloadable prediction reports
- [ ] Larger and more diverse datasets
- [ ] Docker-based deployment
- [ ] Continuous integration and model monitoring

## Developer

**Kolusu Poorna Sai Rahul**

B.Tech | Computer Science and Engineering

Artificial Intelligence & Machine Learning

[GitHub Profile](https://github.com/kavalasujathaa-droid)

---

<div align="center">

**Student Marks Prediction**

Machine Learning · REST API · Full-Stack Development

[Live Demo](https://studentpredication-1.onrender.com/) · [Developer Profile](https://github.com/kavalasujathaa-droid)

If you find this project useful, consider giving the repository a star.

</div>
