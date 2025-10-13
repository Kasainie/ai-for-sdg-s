"""
Visualization Module
Creates plots and charts for model results
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import joblib
import os
from data_preprocessing import load_data, preprocess_data
from model_training import get_feature_importance

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def plot_predictions_vs_actual(y_test, predictions, model_name, save_path='results/predictions_vs_actual.png'):
    """
    Plot predicted vs actual CO2 emissions
    """
    plt.figure(figsize=(10, 6))
    
    plt.scatter(y_test, predictions, alpha=0.6, s=50, edgecolors='k', linewidth=0.5)
    
    # Perfect prediction line
    min_val = min(y_test.min(), predictions.min())
    max_val = max(y_test.max(), predictions.max())
    plt.plot([min_val, max_val], [min_val, max_val], 'r--', lw=2, label='Perfect Prediction')
    
    plt.xlabel('Actual CO2 Emissions (million metric tons)', fontsize=12, fontweight='bold')
    plt.ylabel('Predicted CO2 Emissions (million metric tons)', fontsize=12, fontweight='bold')
    plt.title(f'{model_name}: Predicted vs Actual CO2 Emissions', fontsize=14, fontweight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

def plot_feature_importance(model, feature_names, save_path='results/feature_importance.png'):
    """
    Plot feature importance for tree-based models
    """
    importance_df = get_feature_importance(model, feature_names)
    
    if importance_df is None:
        print("Model does not support feature importance")
        return
    
    plt.figure(figsize=(10, 6))
    
    colors = sns.color_palette("viridis", len(importance_df))
    bars = plt.barh(importance_df['feature'], importance_df['importance'], color=colors, edgecolor='black')
    
    plt.xlabel('Importance Score', fontsize=12, fontweight='bold')
    plt.ylabel('Features', fontsize=12, fontweight='bold')
    plt.title('Feature Importance in Predicting CO2 Emissions', fontsize=14, fontweight='bold')
    plt.gca().invert_yaxis()
    
    # Add value labels
    for i, bar in enumerate(bars):
        width = bar.get_width()
        plt.text(width, bar.get_y() + bar.get_height()/2, 
                f'{width:.3f}', ha='left', va='center', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

def plot_model_comparison(results_df, save_path='results/model_comparison.png'):
    """
    Compare performance of different models
    """
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    metrics = ['r2_score', 'rmse', 'mae']
    titles = ['R² Score (Higher is Better)', 'RMSE (Lower is Better)', 'MAE (Lower is Better)']
    colors = ['#2ecc71', '#e74c3c', '#f39c12']
    
    for idx, (metric, title, color) in enumerate(zip(metrics, titles, colors)):
        ax = axes[idx]
        bars = ax.bar(results_df['model'], results_df[metric], color=color, alpha=0.7, edgecolor='black')
        ax.set_xlabel('Model', fontsize=11, fontweight='bold')
        ax.set_ylabel(metric.upper().replace('_', ' '), fontsize=11, fontweight='bold')
        ax.set_title(title, fontsize=12, fontweight='bold')
        ax.tick_params(axis='x', rotation=15)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.3f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

def plot_correlation_heatmap(data, save_path='results/correlation_heatmap.png'):
    """
    Plot correlation heatmap of features
    """
    plt.figure(figsize=(10, 8))
    
    correlation_matrix = data.corr()
    
    sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8})
    
    plt.title('Feature Correlation Heatmap', fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()

if __name__ == "__main__":
    print("Generating visualizations...")
    
    # Load data and model
    data = load_data()
    X_train, X_test, y_train, y_test, scaler = preprocess_data(data)
    
    # Load best model
    best_model = joblib.load('models/best_model.pkl')
    y_pred = best_model.predict(X_test)
    
    # Load results
    results_df = pd.read_csv('results/model_metrics.csv')
    
    # Create visualizations
    os.makedirs('results', exist_ok=True)
    
    print("\n1. Creating predictions vs actual plot...")
    plot_predictions_vs_actual(y_test, y_pred, 'Best Model (Random Forest)')
    
    print("2. Creating feature importance plot...")
    plot_feature_importance(best_model, X_train.columns)
    
    print("3. Creating model comparison plot...")
    plot_model_comparison(results_df)
    
    print("4. Creating correlation heatmap...")
    plot_correlation_heatmap(data)
    
    print("\n" + "="*60)
    print("All visualizations saved to 'results/' directory!")
    print("="*60)
    print("\nGenerated files:")
    print("  - predictions_vs_actual.png")
    print("  - feature_importance.png")
    print("  - model_comparison.png")
    print("  - correlation_heatmap.png")
