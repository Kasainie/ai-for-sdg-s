"""
Model Training Module
Trains multiple ML models and evaluates their performance
"""

import numpy as np
import pandas as pd
import joblib
import os
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from data_preprocessing import load_data, preprocess_data

def train_models(X_train, y_train):
    """
    Train multiple regression models
    """
    models = {
        'Linear Regression': LinearRegression(),
        'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42, max_depth=10),
        'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42, max_depth=5)
    }
    
    trained_models = {}
    
    print("Training models...")
    for name, model in models.items():
        print(f"\nTraining {name}...")
        model.fit(X_train, y_train)
        trained_models[name] = model
        print(f"{name} training complete!")
    
    return trained_models

def evaluate_models(models, X_test, y_test):
    """
    Evaluate all models and return performance metrics
    """
    results = {}
    
    print("\n" + "="*60)
    print("MODEL EVALUATION RESULTS")
    print("="*60)
    
    for name, model in models.items():
        # Make predictions
        y_pred = model.predict(X_test)
        
        # Calculate metrics
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        results[name] = {
            'model': model,
            'predictions': y_pred,
            'mse': mse,
            'rmse': rmse,
            'mae': mae,
            'r2': r2
        }
        
        print(f"\n{name}:")
        print(f"  R² Score:  {r2:.4f}")
        print(f"  RMSE:      {rmse:.2f}")
        print(f"  MAE:       {mae:.2f}")
    
    print("\n" + "="*60)
    
    return results

def get_feature_importance(model, feature_names):
    """
    Extract feature importance from tree-based models
    """
    if hasattr(model, 'feature_importances_'):
        importance = pd.DataFrame({
            'feature': feature_names,
            'importance': model.feature_importances_
        }).sort_values('importance', ascending=False)
        return importance
    return None

def save_best_model(results, filepath='models/best_model.pkl'):
    """
    Save the best performing model
    """
    # Find best model based on R² score
    best_model_name = max(results.keys(), key=lambda k: results[k]['r2'])
    best_model = results[best_model_name]['model']
    
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    joblib.dump(best_model, filepath)
    
    print(f"\nBest model ({best_model_name}) saved to {filepath}")
    print(f"R² Score: {results[best_model_name]['r2']:.4f}")
    
    return best_model_name, best_model

if __name__ == "__main__":
    print("Loading and preprocessing data...")
    data = load_data()
    X_train, X_test, y_train, y_test, scaler = preprocess_data(data)
    
    print(f"\nTraining set size: {len(X_train)}")
    print(f"Test set size: {len(X_test)}")
    
    # Train models
    models = train_models(X_train, y_train)
    
    # Evaluate models
    results = evaluate_models(models, X_test, y_test)
    
    # Feature importance for Random Forest
    print("\n" + "="*60)
    print("FEATURE IMPORTANCE (Random Forest)")
    print("="*60)
    importance = get_feature_importance(models['Random Forest'], X_train.columns)
    if importance is not None:
        print(importance.to_string(index=False))
    
    # Save best model
    best_model_name, best_model = save_best_model(results)
    
    # Save results for visualization
    os.makedirs('results', exist_ok=True)
    results_df = pd.DataFrame({
        'model': list(results.keys()),
        'r2_score': [results[k]['r2'] for k in results.keys()],
        'rmse': [results[k]['rmse'] for k in results.keys()],
        'mae': [results[k]['mae'] for k in results.keys()]
    })
    results_df.to_csv('results/model_metrics.csv', index=False)
    
    print("\nTraining complete! Run visualization.py to see results.")
