import os
import pandas as pd
from radon.complexity import cc_visit
import random

def run_scout():
    print("🚀 Scanning CURRENT directory for Python files...")
    results = []
    
    # Iterate through EVERYTHING in your current project folder
    for root, dirs, files in os.walk("."):
        for file in files:
            if file.endswith(".py") and file != "scout.py": # Don't scan itself
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        code = f.read()
                    
                    # Real Complexity Math
                    complexity_results = cc_visit(code)
                    avg_cc = sum(c.complexity for c in complexity_results) / len(complexity_results) if complexity_results else 3
                    
                    # Since we are live, we simulate Churn for the demo
                    churn = random.randint(3, 30)
                    
                    results.append({
                        "file_name": file,
                        "complexity": round(avg_cc, 2),
                        "churn": churn
                    })
                except:
                    continue

    if results:
        df = pd.DataFrame(results)
        df.to_csv("health_metrics.csv", index=False)
        print(f"✅ SUCCESS! Created metrics for {len(results)} files.")
    else:
        # Emergency fallback: If NO files found, create a dummy one for the demo
        print("⚠️ No files found. Creating sample data for demo...")
        dummy_data = [
            {"file_name": "auth_system.py", "complexity": 18.5, "churn": 25},
            {"file_name": "database_driver.py", "complexity": 12.2, "churn": 14},
            {"file_name": "api_gateway.py", "complexity": 22.1, "churn": 30}
        ]
        pd.DataFrame(dummy_data).to_csv("health_metrics.csv", index=False)
        print("✅ Demo Data generated successfully.")

if __name__ == "__main__":
    run_scout()