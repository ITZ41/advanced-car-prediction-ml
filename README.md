# Teaching an AI to Price Supercars (Machine Learning Project)

I've always been curious about what actually drives the insane prices of sports cars. Is it just the badge? Or do the numbers on the spec sheet actually tell the story? I decided to build a Machine Learning model to see if I could accurately predict car prices using data.

## 🚀 The Core Idea
The mission was simple: build a model that takes **Horsepower**, **Weight**, and **Engine Size** and spits out a predicted price. 

## 📊 The Data (Real-world Messiness)
I didn't want a perfect, clean dataset. I wanted something that looked like real life. So I put together a list of **120 cars** and intentionally left in some "real world" problems:
- **Missing Info**: Some cars didn't have all their specs listed. I handled this using *Mean Imputation* (filling the gaps with averages).
- **Outliers**: Let's be real—hypercars like a Bugatti or a million-dollar Ferrari would break any normal model. I used the **IQR method** to find these "luxury outliers" and pulled them out so the AI could focus on the cars we actually see on the road.

## 🤖 The Brain: Linear Regression
I went with **Linear Regression** for this. Why? Because it's clear. It shows exactly how much each extra horsepower adds to the price tag.

### How did it do?
- **Accuracy (R2 Score)**: **0.94**. Honestly, better than I expected. The model explains about 94% of why these cars are priced the way they are.
- **Error (MAE)**: **~$9,600**. On average, the AI's guess is within 10k of the actual price. Not bad for a first version.

## 📉 See for Yourself
Check out the `ml_results.png` file. It shows the "Actual vs. Predicted" prices. If the dots are on the line, the AI is spot on.

![Results](ml_results.png)

## 🛠️ How to run it
If you want to play with the data or retrain the model:
1. Run `python data_collector.py` (this gets the data ready).
2. Run `python ml_processor.py` (this trains the AI and saves the plot).

---
*Built with Python, Scikit-Learn, and a bit of curiosity.*
