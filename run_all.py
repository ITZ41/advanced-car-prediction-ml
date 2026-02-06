import os
import subprocess
import sys

def main():
    print("Starting Advanced Data-Driven Insight Agent Pipeline...")
    
    # Run Data Collection
    subprocess.run([sys.executable, 'advanced-car-ml-project/data_collector.py'])
    
    # Run ML Processing
    subprocess.run([sys.executable, 'advanced-car-ml-project/ml_processor.py'])
    
    print("\nProject pipeline completed successfully.")

if __name__ == "__main__":
    main()
