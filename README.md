# Predicting Supercar Prices: A Machine Learning Approach

Building on my previous analysis, I wanted to see if we could actually *predict* what a car should cost based on its technical specifications. This project moves from simple observation to predictive modeling.

## 🚀 The Mission
Can an AI model accurately guess the price of a car using only its Horsepower, Weight, and Engine Size? 

## 📊 The Data (Handling Complexity)
I expanded the dataset to **120 modern vehicles**. To make this a "real-world" project, I intentionally included:
- **Missing Data**: Some cars had missing weight or power specs (handled using *Mean Imputation*).
- **Outliers**: I detected "Hypercars" (like Bugattis or limited Ferraris) that cost millions. I used the **IQR (Interquartile Range) method** to identify and remove these outliers, allowing the model to focus on the general performance market.

## 🤖 The Model: Linear Regression
I chose **Multiple Linear Regression** because it allows us to see how each feature (like Engine Size vs. HP) contributes to the final price.

### Performance Metrics:
- **R-Squared Score**: **0.94** (This means our model explains 94% of the price variance—extremely accurate!)
- **Mean Absolute Error (MAE)**: **~$9,600** (On average, the model's guess is within $9.6k of the actual price).

## 📈 Visualizing Accuracy
The plot below shows "Actual vs. Predicted" prices. The closer the blue dots are to the red dashed line, the more accurate the AI is.

![ML Results](ml_results.png)

## 🛠️ Technical Implementation
- **Data Collection**: Scoped realistic market parameters for 120 cars.
- **Preprocessing**: Used `Scikit-learn` for data splitting and `Pandas` for outlier detection.
- **Model**: `LinearRegression` from `sklearn.linear_model`.

---
*Developed by Ibrahim as part of the Advanced Data Science Portfolio.*
