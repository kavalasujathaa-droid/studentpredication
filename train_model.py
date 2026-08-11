import os
import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Set aesthetic style for charts
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.size'] = 11

def main():
    print("=" * 60)
    print("PHASE 1 & 2: STUDENT MARKS PREDICTION ML PIPELINE")
    print("=" * 60)

    # 1. Ensure Directories Exist
    os.makedirs('data', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    os.makedirs('outputs', exist_ok=True)

    dataset_path = os.path.join('data', 'dataset.csv')
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(f"Dataset not found at {dataset_path}")

    # 2. Load & Inspect Dataset
    df = pd.read_csv(dataset_path)
    print(f"\n[DATASET INSPECTION]")
    print(f"Total Rows: {len(df)}")
    print(f"Total Columns: {len(df.columns)}")
    print(f"Columns: {df.columns.tolist()}")
    print(f"Missing Values:\n{df.isnull().sum()}")
    print(f"Duplicate Rows: {df.duplicated().sum()}")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nDescriptive Statistics:\n{df.describe()}")

    # Target & Features definition
    target_col = 'Performance Index'
    feature_cols = [c for c in df.columns if c != target_col]

    X = df[feature_cols]
    y = df[target_col]

    # Categorical and numerical columns
    categorical_cols = ['Extracurricular Activities']
    numerical_cols = ['Hours Studied', 'Previous Scores', 'Sleep Hours', 'Sample Question Papers Practiced']

    print(f"\nFeatures ({len(feature_cols)}): {feature_cols}")
    print(f"Target Column: {target_col}")

    # 3. Generate EDA Charts
    print("\n[GENERATING EDA CHARTS]")
    
    # 3a. Target Distribution
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df[target_col], kde=True, color='#2563eb', bins=30, ax=ax)
    ax.set_title("Distribution of Student Marks (Performance Index)", fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("Performance Index (Marks)", fontsize=12)
    ax.set_ylabel("Count", fontsize=12)
    plt.tight_layout()
    plt.savefig('outputs/student_marks_distribution.png', dpi=300)
    plt.close()
    print(" -> Saved outputs/student_marks_distribution.png")

    # 3b. Correlation Heatmap (encoding categorical temporarily for corr matrix)
    df_corr = df.copy()
    df_corr['Extracurricular Activities'] = df_corr['Extracurricular Activities'].map({'Yes': 1, 'No': 0})
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(df_corr.corr(), annot=True, cmap='Blues', fmt='.2f', linewidths=0.5, ax=ax)
    ax.set_title("Feature Correlation Heatmap", fontsize=14, fontweight='bold', pad=15)
    plt.tight_layout()
    plt.savefig('outputs/correlation_heatmap.png', dpi=300)
    plt.close()
    print(" -> Saved outputs/correlation_heatmap.png")

    # 3c. Key Feature vs Marks Scatter Plots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    sns.scatterplot(data=df, x='Hours Studied', y='Performance Index', alpha=0.4, color='#3b82f6', ax=ax1)
    sns.regplot(data=df, x='Hours Studied', y='Performance Index', scatter=False, color='#1d4ed8', ax=ax1)
    ax1.set_title("Hours Studied vs Performance Index", fontsize=13, fontweight='bold')
    ax1.set_xlabel("Hours Studied per Day")
    ax1.set_ylabel("Performance Index")

    sns.scatterplot(data=df, x='Previous Scores', y='Performance Index', alpha=0.4, color='#10b981', ax=ax2)
    sns.regplot(data=df, x='Previous Scores', y='Performance Index', scatter=False, color='#047857', ax=ax2)
    ax2.set_title("Previous Scores vs Performance Index", fontsize=13, fontweight='bold')
    ax2.set_xlabel("Previous Exam Scores")
    ax2.set_ylabel("Performance Index")

    plt.tight_layout()
    plt.savefig('outputs/hours_vs_marks.png', dpi=300)
    plt.close()
    print(" -> Saved outputs/hours_vs_marks.png")

    # 4. Train / Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(f"\nTrain set shape: {X_train.shape}, Test set shape: {X_test.shape}")

    # 5. Build Preprocessor
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numerical_cols),
            ('cat', OneHotEncoder(drop='first', handle_unknown='ignore'), categorical_cols)
        ]
    )

    # 6. Model Training & Comparison
    from sklearn.tree import DecisionTreeRegressor

    models = {
        'Linear Regression': LinearRegression(),
        'Decision Tree': DecisionTreeRegressor(max_depth=6, random_state=42),
        'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
        'KNN Regressor': KNeighborsRegressor(n_neighbors=5)
    }

    results = []
    trained_pipelines = {}

    print("\n[MODEL TRAINING & EVALUATION]")
    for name, regressor in models.items():
        pipeline = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('regressor', regressor)
        ])
        
        # Train model
        pipeline.fit(X_train, y_train)
        trained_pipelines[name] = pipeline

        # Predictions
        y_train_pred = pipeline.predict(X_train)
        y_test_pred = pipeline.predict(X_test)

        # Train metrics
        train_mae = mean_absolute_error(y_train, y_train_pred)
        train_r2 = r2_score(y_train, y_train_pred)

        # Test metrics
        test_mae = mean_absolute_error(y_test, y_test_pred)
        test_mse = mean_squared_error(y_test, y_test_pred)
        test_rmse = np.sqrt(test_mse)
        test_r2 = r2_score(y_test, y_test_pred)

        results.append({
            'Model': name,
            'Train MAE': round(train_mae, 4),
            'Train R2': round(train_r2, 4),
            'Test MAE': round(test_mae, 4),
            'Test MSE': round(test_mse, 4),
            'Test RMSE': round(test_rmse, 4),
            'Test R2': round(test_r2, 4)
        })

    results_df = pd.DataFrame(results)
    print("\n" + results_df.to_string(index=False))

    # 7. Select Best Model
    # Sort by Test R2 descending, then Test RMSE ascending
    best_model_name = results_df.sort_values(by=['Test R2', 'Test RMSE'], ascending=[False, True]).iloc[0]['Model']
    best_pipeline = trained_pipelines[best_model_name]
    print(f"\n>>> Best Performing Model Selected: {best_model_name} <<<")

    # Save Best Model Pipeline
    model_save_path = os.path.join('models', 'student_marks_model.joblib')
    joblib.dump(best_pipeline, model_save_path)
    print(f" -> Saved winning model pipeline to {model_save_path}")

    # 8. Evaluation Visualizations
    # 8a. Model Comparison Chart
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    sns.barplot(data=results_df, x='Model', y='Test RMSE', palette='Blues_r', ax=ax1)
    ax1.set_title("Model Comparison - Root Mean Squared Error (Lower is Better)", fontsize=12, fontweight='bold')
    ax1.set_ylabel("RMSE (Marks Units)")
    ax1.set_xticklabels(ax1.get_xticklabels(), rotation=15)

    sns.barplot(data=results_df, x='Model', y='Test R2', palette='Greens_r', ax=ax2)
    ax2.set_title("Model Comparison - R² Score (Higher is Better)", fontsize=12, fontweight='bold')
    ax2.set_ylabel("R² Variance Explained")
    ax2.set_ylim(0, 1.05)
    ax2.set_xticklabels(ax2.get_xticklabels(), rotation=15)

    plt.tight_layout()
    plt.savefig('outputs/model_comparison.png', dpi=300)
    plt.close()
    print(" -> Saved outputs/model_comparison.png")

    # 8b. Actual vs Predicted Plot for Winning Model
    y_test_pred_best = best_pipeline.predict(X_test)
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(y_test, y_test_pred_best, alpha=0.3, color='#2563eb', label='Predictions')
    ax.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2, label='Ideal 1:1 Line')
    ax.set_title(f"Actual vs Predicted Marks ({best_model_name})", fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("Actual Performance Index", fontsize=12)
    ax.set_ylabel("Predicted Performance Index", fontsize=12)
    ax.legend()
    plt.tight_layout()
    plt.savefig('outputs/actual_vs_predicted.png', dpi=300)
    plt.close()
    print(" -> Saved outputs/actual_vs_predicted.png")

    print("\n[PHASE 1 & 2 PIPELINE COMPLETED SUCCESSFULLY]")

if __name__ == '__main__':
    main()
