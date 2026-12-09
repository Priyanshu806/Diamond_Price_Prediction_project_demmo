
from flask import Flask, render_template, request
from src.pipelines.prediction_pipeline import CustomData, PredictPipeline

app = Flask(__name__)


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# DIAMOND PRICE PREDICTION
@app.route("/predict", methods=["GET", "POST"])
def predict_datapoint():

    # Display prediction form
    if request.method == "GET":
        return render_template("form.html")

    try:
        # Get user input from HTML form
        data = CustomData(
            carat=float(request.form.get("carat")),
            depth=float(request.form.get("depth")),
            table=float(request.form.get("table")),
            x=float(request.form.get("x")),
            y=float(request.form.get("y")),
            z=float(request.form.get("z")),
            cut=request.form.get("cut"),
            color=request.form.get("color"),
            clarity=request.form.get("clarity")
        )

        # Convert input into DataFrame
        features = data.get_data_as_dataframe()

        # Load prediction pipeline
        predict_pipeline = PredictPipeline()

        # Generate prediction
        prediction = predict_pipeline.predict(features)

        # Format predicted price
        result = round(float(prediction[0]), 2)

        # Display prediction result
        return render_template(
            "form.html",
            final_result=result
        )

    except Exception as e:
        print("Prediction Error:", e)

        return render_template(
            "form.html",
            error="Unable to predict price. Please check your input values."
        )


# RUN FLASK APPLICATION
if __name__ == "__main__":
    print("Starting Diamond Price Prediction Application...")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
