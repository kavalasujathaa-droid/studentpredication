# 🎓 Viva Defense Q&A — Student Marks Prediction

Quick, memorizable 15–20 second answers for viva examination defense.

---

### Q1: What is the main objective of this project?
> **Answer**: To predict a student's final exam score (`Performance Index` from 0 to 100) using supervised machine learning based on academic features like study hours, previous scores, sleep hours, and practice papers.

---

### Q2: Why is this a Regression problem instead of Classification?
> **Answer**: Because the target variable (`Performance Index`) is continuous numerical data (e.g. 81.55 marks). Classification predicts discrete categories (e.g. Pass/Fail), whereas Regression predicts exact numeric values on a continuous scale.

---

### Q3: What is Supervised Learning?
> **Answer**: Supervised learning is an ML paradigm where the model is trained on labeled data containing both input features ($X$) and ground-truth target values ($y$). The model learns a mathematical mapping function $y = f(X)$.

---

### Q4: What features were used in your model?
> **Answer**: 5 key features:
> 1. `Hours Studied` (Numeric)
> 2. `Previous Scores` (Numeric)
> 3. `Extracurricular Activities` (Categorical: Yes/No)
> 4. `Sleep Hours` (Numeric)
> 5. `Sample Question Papers Practiced` (Numeric)

---

### Q5: Why split data into Train and Test sets (80/20 split)?
> **Answer**: To evaluate how well the model generalizes to unseen data. Training on 80% (8,000 samples) allows model learning, while testing on 20% (2,000 samples) tests performance on unseen inputs to detect overfitting.

---

### Q6: Why compare multiple algorithms (Linear Regression, Decision Tree, Random Forest, KNN)?
> **Answer**: Different algorithms make different mathematical assumptions about data structure. Benchmarking multiple models ensures we pick the one with the lowest generalization error and highest $R^2$ score rather than guessing.

---

### Q7: What do MAE, RMSE, and $R^2$ mean in plain terms?
> **Answer**:
> - **MAE (Mean Absolute Error)**: Average magnitude of errors in marks units. (Our Linear Regression = **1.57 marks**).
> - **RMSE (Root Mean Squared Error)**: Standard deviation of residuals, penalizing larger errors more heavily. (Our model = **1.97 marks**).
> - **$R^2$ Score (Coefficient of Determination)**: Proportion of variance in student marks explained by the model features. (Our model = **0.9895**, or 98.95% variance explained).

---

### Q8: What is Overfitting and Data Leakage, and how did you prevent them?
> **Answer**:
> - **Overfitting**: When a model memorizes training data but fails on test data. We detected this in Random Forest (Train MAE 0.72 vs Test MAE 1.77) and chose Linear Regression instead.
> - **Data Leakage**: When test information contaminates model training. We prevented leakage by wrapping preprocessing (`StandardScaler` and `OneHotEncoder`) into an scikit-learn `Pipeline` fitted strictly on training data.

---

### Q9: Why save the model with Joblib instead of retraining inside the `/predict` request?
> **Answer**: Retraining on every API request is computationally expensive, slow, and non-deterministic. Saving the trained model pipeline with Joblib allows instant loading into memory at server startup for fast sub-millisecond inference.

---

### Q10: Why use FastAPI instead of Flask?
> **Answer**: FastAPI is faster (built on Starlette & Pydantic), provides automatic JSON schema validation with Pydantic, generates interactive OpenAPI/Swagger documentation (`/docs`) out of the box, and supports asynchronous request handling.

---

### Q11: How does the React frontend communicate with FastAPI?
> **Answer**: The React frontend sends an HTTP `POST` request to `http://127.0.0.1:8000/predict` with a JSON payload of feature inputs. FastAPI validates the payload using Pydantic, passes it to the loaded Joblib model pipeline, and returns `{"predicted_marks": 87.87}`.

---

### Q12: Walk me through the end-to-end data flow.
> **Answer**:
> 1. User adjusts sliders in React UI and clicks **Predict Marks**.
> 2. React sends JSON payload to FastAPI `POST /predict`.
> 3. Pydantic validates input ranges.
> 4. `ModelService` converts JSON into Pandas DataFrame.
> 5. Joblib `Pipeline` scales numeric inputs, encodes categorical inputs, and feeds them to the Linear Regressor.
> 6. Predicted score is formatted and returned to React to render the result card.
