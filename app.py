
# Import required libraries
from flask import Flask, render_template, request
import pickle
import pandas as pd

# Create Flask application
app = Flask(__name__)

# Load the trained machine learning model
with open("Wine_quality.pkl", "rb") as file:
    model = pickle.load(file)


# Define the exact feature order expected by the model
features = [
    "fixed acidity",
    "volatile acidity",
    "citric acid",
    "residual sugar",
    "chlorides",
    "free sulfur dioxide",
    "total sulfur dioxide",
    "density",
    "pH",
    "sulphates",
    "alcohol"
]


# Home page
@app.route("/")
def home():
    return render_template(
        "index.html",
        prediction=None,
        error=None
    )


# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Get input values from HTML form
        input_data = {}

        for feature in features:
            input_data[feature] = float(request.form[feature])

        # Convert input into DataFrame
        input_df = pd.DataFrame(
            [input_data],
            columns=features
        )

        # Validate inputs against dataset ranges
        ranges = {
            "fixed acidity": (4.6, 15.9),
            "volatile acidity": (0.12, 1.58),
            "citric acid": (0, 1),
            "residual sugar": (0.9, 15.5),
            "chlorides": (0.012, 0.611),
            "free sulfur dioxide": (1, 68),
            "total sulfur dioxide": (6, 289),
            "density": (0.99007, 1.00369),
            "pH": (2.74, 4.01),
            "sulphates": (0.33, 2.00),
            "alcohol": (8.4, 14.9)
        }

        for feature, (minimum, maximum) in ranges.items():
            value = input_data[feature]

            if not minimum <= value <= maximum:
                raise ValueError(
                    f"{feature} must be between {minimum} and {maximum}."
                )

        # Predict wine quality
        prediction = model.predict(input_df)[0]

        # Display prediction result
        return render_template(
            "index.html",
            prediction=int(prediction),
            error=None
        )

    except ValueError as e:

        return render_template(
            "index.html",
            prediction=None,
            error=str(e)
        )

    except Exception as e:

        return render_template(
            "index.html",
            prediction=None,
            error="Prediction failed: " + str(e)
        )


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)
