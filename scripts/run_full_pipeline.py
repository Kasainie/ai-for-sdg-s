"""
Complete ML Pipeline Runner
Executes the entire workflow from data generation to visualization
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from data_preprocessing import generate_climate_data, preprocess_data, save_data
from model_training import train_models, evaluate_models, save_best_model
from visualization import (plot_predictions_vs_actual, plot_feature_importance, 
                          plot_model_comparison, plot_correlation_heatmap)
import pandas as pd

def main():
    """
    Run the complete ML pipeline
    """
    print("="*60)
    print("AI FOR SUSTAINABLE DEVELOPMENT")
    print("SDG 13: Climate Action - CO2 Emissions Prediction")
    print("="*60)
    
    # Step 1: Generate and save data
    print("\n[STEP 1] Generating climate data...")
    data = generate_climate_data(n_samples=1000)
    save_data(data)
    print(f"✓ Generated {len(data)} samples")
    
    # Step 2: Preprocess data
    print("\n[STEP 2] Preprocessing data...")
    X_train, X_test, y_train, y_test, scaler = preprocess_data(data)
    print(f"✓ Training set: {len(X_train)} samples")
    print(f"✓ Test set: {len(X_test)} samples")
    
    # Step 3: Train models
    print("\n[STEP 3] Training models...")
    models = train_models(X_train, y_train)
    print(f"✓ Trained {len(models)} models")
    
    # Step 4: Evaluate models
    print("\n[STEP 4] Evaluating models...")
    results = evaluate_models(models, X_test, y_test)
    
    # Step 5: Save best model
    print("\n[STEP 5] Saving best model...")
    best_model_name, best_model = save_best_model(results)
    
    # Save metrics
    os.makedirs('results', exist_ok=True)
    results_df = pd.DataFrame({
        'model': list(results.keys()),
        'r2_score': [results[k]['r2'] for k in results.keys()],
        'rmse': [results[k]['rmse'] for k in results.keys()],
        'mae': [results[k]['mae'] for k in results.keys()]
    })
    results_df.to_csv('results/model_metrics.csv', index=False)
    
    # Step 6: Generate visualizations
    print("\n[STEP 6] Generating visualizations...")
    y_pred = best_model.predict(X_test)
    
    plot_predictions_vs_actual(y_test, y_pred, best_model_name)
    plot_feature_importance(best_model, X_train.columns)
    plot_model_comparison(results_df)
    plot_correlation_heatmap(data)
    
    print("\n" + "="*60)
    print("PIPELINE COMPLETE!")
    print("="*60)
    print("\n📊 Results saved in 'results/' directory")
    print("🤖 Best model saved in 'models/' directory")
    print("📈 Visualizations ready for presentation")
    
    print("\n🌍 Impact on SDG 13 - Climate Action:")
    print("  • Identified key drivers of CO2 emissions")
    print("  • Created predictive tool for emission forecasting")
    print("  • Provided insights for climate policy decisions")
    
    print("\n⚠️  Ethical Considerations:")
    print("  • Model may be biased toward developed countries")
    print("  • Predictions should guide, not dictate policy")
    print("  • Regular updates needed for changing climate landscape")

if __name__ == "__main__":
    main()
