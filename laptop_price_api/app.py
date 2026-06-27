# from flask import Flask, request, jsonify
# import pandas as pd
# import pickle

# app = Flask(__name__)

# import os


# # Load model
# with open("model/laptop_model.pkl", "rb") as f:
#     model = pickle.load(f)

# with open("model/feature_columns.pkl", "rb") as f:
#     columns = pickle.load(f)


# @app.route("/")
# def home():
#     return jsonify({
#         "message": "Laptop Price Prediction API Running"
#     })


# @app.route("/predict", methods=["POST"])
# def predict():

#     data = request.get_json()

#     input_df = pd.DataFrame([data])

#     # Match training columns
#     input_df = input_df.reindex(columns=columns, fill_value=0)

#     prediction = model.predict(input_df)

#     return jsonify({
#         "predicted_price": float(prediction[0])
#     })


# if __name__ == "__main__":
#     app.run(debug=True)


from flask import Flask, render_template, request
import pandas as pd
import pickle

app = Flask(__name__)

# Load model
with open("model/laptop_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("model/feature_columns.pkl", "rb") as f:
    columns = pickle.load(f)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        ram = float(request.form["ram"])
        weight = float(request.form["weight"])

        data = {
            "Ram": ram,
            "Weight": weight
        }

        input_df = pd.DataFrame([data])

        input_df = input_df.reindex(columns=columns, fill_value=0)

        prediction = model.predict(input_df)

        result = round(float(prediction[0]), 2)

        return render_template(
            "index.html",
            prediction_text=f"Predicted Laptop Price: ₹ {result}"
        )

    except Exception as e:
        return render_template(
            "index.html",
            prediction_text=f"Error: {str(e)}"
        )


if __name__ == "__main__":
    app.run(debug=True)