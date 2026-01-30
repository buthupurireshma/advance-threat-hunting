import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.metrics import classification_report
import joblib

def train_models(data_path):
    # Load preprocessed data
    df = pd.read_csv(data_path)
    X = df.drop('Label', axis=1)
    y = df['Label']
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    # Train supervised model (Random Forest)
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)

    # Evaluate supervised model
    y_pred = rf_model.predict(X_test)
    print("Supervised Model Evaluation:")
    print(classification_report(y_test, y_pred))

    # Save the supervised model
    joblib.dump(rf_model, "models/supervised_model.pkl")

    # Train unsupervised model (Isolation Forest)
    iso_model = IsolationForest(n_estimators=100, contamination=0.01, random_state=42)
    iso_model.fit(X)

    # Save the unsupervised model
    joblib.dump(iso_model, "models/anomaly_detector.pkl")
    print("Models trained and saved!")

# Example usage
train_models("data/processed/CICIDS2017_processed.csv")
