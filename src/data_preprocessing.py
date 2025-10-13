"""
Data Preprocessing Module
Generates synthetic climate data and prepares it for ML training
"""

import numpy as np
import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def generate_climate_data(n_samples=1000, random_state=42):
    """
    Generate synthetic climate data based on realistic patterns
    
    Features:
    - gdp_per_capita: GDP per capita in USD
    - population: Population in millions
    - energy_consumption: Energy consumption in TWh
    - renewable_energy_pct: Percentage of renewable energy
    - industrial_output: Industrial output index
    
    Target:
    - co2_emissions: CO2 emissions in million metric tons
    """
    np.random.seed(random_state)
    
    # Generate features with realistic ranges
    gdp_per_capita = np.random.uniform(1000, 80000, n_samples)
    population = np.random.uniform(1, 1400, n_samples)
    energy_consumption = np.random.uniform(10, 7000, n_samples)
    renewable_energy_pct = np.random.uniform(5, 80, n_samples)
    industrial_output = np.random.uniform(20, 100, n_samples)
    
    # Generate CO2 emissions with realistic relationships
    # Higher energy consumption and industrial output increase emissions
    # Higher renewable energy percentage decreases emissions
    co2_emissions = (
        0.3 * energy_consumption +
        0.2 * industrial_output +
        0.0001 * gdp_per_capita * population -
        0.5 * renewable_energy_pct +
        np.random.normal(0, 50, n_samples)  # Add noise
    )
    
    # Ensure no negative emissions
    co2_emissions = np.maximum(co2_emissions, 0)
    
    # Create DataFrame
    data = pd.DataFrame({
        'gdp_per_capita': gdp_per_capita,
        'population': population,
        'energy_consumption': energy_consumption,
        'renewable_energy_pct': renewable_energy_pct,
        'industrial_output': industrial_output,
        'co2_emissions': co2_emissions
    })
    
    return data

def preprocess_data(data, test_size=0.2, random_state=42):
    """
    Preprocess data for ML training
    
    Steps:
    1. Split features and target
    2. Train-test split
    3. Feature scaling
    """
    # Separate features and target
    X = data.drop('co2_emissions', axis=1)
    y = data['co2_emissions']
    
    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    
    # Scale features (important for many ML algorithms)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Convert back to DataFrames for easier handling
    X_train_scaled = pd.DataFrame(X_train_scaled, columns=X.columns)
    X_test_scaled = pd.DataFrame(X_test_scaled, columns=X.columns)
    
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler

def save_data(data, filepath='data/climate_data.csv'):
    """Save generated data to CSV file"""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    data.to_csv(filepath, index=False)
    print(f"Data saved to {filepath}")

def load_data(filepath='data/climate_data.csv'):
    """Load data from CSV file"""
    return pd.read_csv(filepath)

if __name__ == "__main__":
    print("Generating climate data...")
    data = generate_climate_data(n_samples=1000)
    
    print("\nDataset Statistics:")
    print(data.describe())
    
    print("\nCorrelation with CO2 emissions:")
    correlations = data.corr()['co2_emissions'].sort_values(ascending=False)
    print(correlations)
    
    # Save data
    save_data(data)
    
    print("\nData preprocessing complete!")
    print(f"Dataset shape: {data.shape}")
    print(f"Features: {list(data.columns[:-1])}")
    print(f"Target: co2_emissions")
