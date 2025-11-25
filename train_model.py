import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle
import os

# DEBUG: Show current directory
print("📁 Current dir:", os.getcwd())

# Load CSV
try:
    df = pd.read_csv("phishing.csv")
    print("✅ CSV loaded successfully")
except Exception as e:
    print("❌ Error loading CSV:", e)
    exit()

# Split data
try:
    X = df.drop(['Result'], axis=1)
    y = df['Result']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    with open("phishing_model.pkl", "wb") as f:
        pickle.dump(model, f)

    print("✅ Model trained and saved as phishing_model.pkl")

except Exception as e:
    print("❌ Error during training:", e)
