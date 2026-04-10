from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Load the learned intelligence (the .pkl file)
model = joblib.load('energy_forecast_model.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    # Expects JSON data: {"hour": 14, "day": 2}
    data = request.get_json()
    
    # Format the data for the model
    features = np.array([[data['hour'], data['day']]])
    prediction = model.predict(features)
    
    return jsonify({
        'status': 'success',
        'predicted_energy': float(prediction[0])
    })

if __name__ == '__main__':
    app.run(debug=True)
