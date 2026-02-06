import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import matplotlib.pyplot as plt
import seaborn as sns

def process_and_train():
    # 1. Load Data
    df = pd.read_csv('advanced-car-ml-project/raw_car_data.csv')
    print("--- Step 2: Processing & Data Cleaning ---")
    
    # 2. Handling Missing Data
    print(f"Missing values before: \n{df.isnull().sum()}")
    # Strategy: Mean Imputation for numerical values
    df['Horsepower'] = df['Horsepower'].fillna(df['Horsepower'].mean())
    df['Weight_KG'] = df['Weight_KG'].fillna(df['Weight_KG'].mean())
    print("Handled missing values using Mean Imputation.")
    
    # 3. Handling Outliers
    # Identify outliers using Interquartile Range (IQR) for Price
    Q1 = df['Price_USD'].quantile(0.25)
    Q3 = df['Price_USD'].quantile(0.75)
    IQR = Q3 - Q1
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df[df['Price_USD'] > upper_bound]
    print(f"Detected {len(outliers)} luxury outliers (Price > ${upper_bound:,.0f}).")
    
    # Strategy: Remove extreme outliers to improve model generalizability
    df_clean = df[df['Price_USD'] <= upper_bound]
    print(f"Data size after outlier removal: {len(df_clean)} rows.")
    
    # 4. Feature Selection & Model Training
    print("\n--- Step 3: Predictive Analysis (Machine Learning) ---")
    X = df_clean[['Horsepower', 'Weight_KG', 'Engine_Size_L']]
    y = df_clean['Price_USD']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # 5. Evaluation
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    
    print(f"Model R-Squared Score: {r2:.4f}")
    print(f"Mean Absolute Error: ${mae:,.2f}")
    
    # 6. Visualization
    print("\n--- Step 4: Visualization ---")
    plt.figure(figsize=(10, 6))
    plt.scatter(y_test, predictions, alpha=0.6, color='blue', label='Predictions')
    plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], '--r', linewidth=2, label='Perfect Prediction')
    plt.title('Actual vs Predicted Car Prices (Linear Regression)', fontsize=14)
    plt.xlabel('Actual Price (USD)')
    plt.ylabel('Predicted Price (USD)')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.savefig('advanced-car-ml-project/ml_results.png', dpi=300)
    print("Model trained and results saved to ml_results.png")
    
    return model

if __name__ == "__main__":
    process_and_train()
