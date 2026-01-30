import joblib
import numpy as np

# Load trained models
supervised_model = joblib.load("models/supervised_model.pkl")
anomaly_model = joblib.load("models/anomaly_detector.pkl")

def analyze_packet(packet_features):
    """
    Simulates analyzing a packet with trained models.
    packet_features: List of features for the packet.
    """
    # Convert to proper input format
    packet_features = np.array(packet_features).reshape(1, -1)

    # Predict using supervised model
    prediction = supervised_model.predict(packet_features)
    if prediction[0] == 1:
        return "Attack Detected"

    # Predict using anomaly detector
    anomaly = anomaly_model.predict(packet_features)
    if anomaly[0] == -1:
        return "Anomaly Detected"

    return "Normal Traffic"

# Example packet (replace with real-time packet capture)
packet_example = [0.1, 0.2, 0.3, 0.4, ...]  # Replace with actual features
print(analyze_packet(packet_example))
