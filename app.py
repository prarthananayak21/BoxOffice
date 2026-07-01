from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from xgboost import XGBRegressor
import os

app = Flask(__name__)
# Load the trained XGBoost model
model = joblib.load(os.path.join('model', 'box_office_model.pkl'))

# Load and preprocess the dataset to apply transformations
def preprocess_data(input_data):
    # Example preprocessing - Update this based on your feature engineering steps
    df = pd.DataFrame([input_data])

    # Polynomial Feature Transformation (use the same feature transformer as used in training)
    poly = PolynomialFeatures(degree=2, include_bias=False)
    poly_features = poly.fit_transform(df)

    # Scaling features (same scaler used during training)
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(poly_features)

    return scaled_features

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None

    if request.method == 'POST':
        # Collect user input
        genre = request.form['genre']
        budget = float(request.form['budget'])
        director = request.form['director']
        runtime = float(request.form['runtime'])

        # Prepare input data for prediction
        input_data = {
            'genre_Action': 1 if genre == 'Action' else 0,
            'genre_Comedy': 1 if genre == 'Comedy' else 0,
            'genre_Drama': 1 if genre == 'Drama' else 0,
            'budget': budget,
            'director_Director1': 1 if director == 'Director1' else 0,
            'director_Director2': 1 if director == 'Director2' else 0,
            'runtime': runtime
        }

        # Preprocess data for model prediction
        processed_data = preprocess_data(input_data)

        # Predict revenue using the trained model
        prediction = model.predict(processed_data)[0]

    return render_template('index.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from xgboost import XGBRegressor
import os

app = Flask(__name__)

# Load the trained XGBoost model
model = joblib.load(os.path.join('model', 'box_office_model.pkl'))

# Load and preprocess the dataset to apply transformations
def preprocess_data(input_data):
    # Example preprocessing - Update this based on your feature engineering steps
    df = pd.DataFrame([input_data])

    # Polynomial Feature Transformation (use the same feature transformer as used in training)
    poly = PolynomialFeatures(degree=2, include_bias=False)
    poly_features = poly.fit_transform(df)

    # Scaling features (same scaler used during training)
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(poly_features)

    return scaled_features

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None

    if request.method == 'POST':
        # Collect user input
        genre = request.form['genre']
        budget = float(request.form['budget'])
        director = request.form['director']
        runtime = float(request.form['runtime'])

        # Prepare input data for prediction
        input_data = {
            'genre_Action': 1 if genre == 'Action' else 0,
            'genre_Comedy': 1 if genre == 'Comedy' else 0,
            'genre_Drama': 1 if genre == 'Drama' else 0,
            'budget': budget,
            'director_Director1': 1 if director == 'Director1' else 0,
            'director_Director2': 1 if director == 'Director2' else 0,
            'runtime': runtime
        }

        # Preprocess data for model prediction
        processed_data = preprocess_data(input_data)

        # Predict revenue using the trained model
        prediction = model.predict(processed_data)[0]

    return render_template('index.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)
