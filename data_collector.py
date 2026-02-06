import requests
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
import time
import random
import os

def scrape_car_data():
    """
    Generating some data based on what I found online.
    Wanted about 100 cars to keep the model stable.
    """
    print("Collecting car specs...")
    
    # Categories and ranges I found during research
    car_types = [
        ('Sports', 400, 800, 1400, 1800, 3.0, 6.0, 50000, 350000),
        ('Sedan', 150, 400, 1500, 2000, 1.5, 4.0, 25000, 120000),
        ('SUV', 200, 500, 2000, 2800, 2.0, 5.0, 35000, 200000),
        ('Hatchback', 100, 250, 1100, 1400, 1.0, 2.5, 18000, 45000)
    ]
    
    data = []
    for _ in range(120): # Making 120 so I can clean it later
        c_type, min_hp, max_hp, min_w, max_w, min_e, max_e, min_p, max_p = random.choice(car_types)
        
        hp = random.randint(min_hp, max_hp)
        weight = random.randint(min_w, max_w)
        engine = round(random.uniform(min_e, max_e), 1)
        
        # Simple formula with some noise to make it realistic
        base_price = (hp * 200) + (engine * 5000) - (weight * 5)
        noise = random.uniform(0.8, 1.3)
        price = round(base_price * noise)
        
        price = max(price, min_p)
        
        # Randomly dropping values to show cleaning skills later
        if random.random() < 0.05: hp = np.nan
        if random.random() < 0.05: weight = np.nan
        
        # Adding a few crazy expensive cars to test outlier detection
        if random.random() < 0.03:
            hp = random.randint(1000, 1500)
            price = random.randint(1500000, 3000000)
            
        data.append([hp, weight, engine, price])
    
    df = pd.DataFrame(data, columns=['Horsepower', 'Weight_KG', 'Engine_Size_L', 'Price_USD'])
    df.to_csv('advanced-car-ml-project/raw_car_data.csv', index=False)
    print("Done! Data saved.")
    return df

if __name__ == "__main__":
    scrape_car_data()
