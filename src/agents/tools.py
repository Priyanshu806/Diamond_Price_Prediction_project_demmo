
from langchain_core.tools import tool

from src.pipelines.prediction_pipeline import (
    CustomData,
    PredictPipeline
)


@tool
def estimate_diamond_price(
    carat: float,
    depth: float,
    table: float,
    x: float,
    y: float,
    z: float,
    cut: str,
    color: str,
    clarity: str
) -> str:
    """
    Predict diamond price using the existing trained ML model.
    All nine diamond features must be provided.
    """

    try:

        # Validate numerical inputs
        measurements = [carat, depth, table, x, y, z]

        if any(value <= 0 for value in measurements):
            return "Error: All numerical measurements must be positive."

        # Create diamond input
        diamond_data = CustomData(
            carat=carat,
            depth=depth,
            table=table,
            x=x,
            y=y,
            z=z,
            cut=cut,
            color=color,
            clarity=clarity
        )

        # Convert input to DataFrame
        features = diamond_data.get_data_as_dataframe()

        # Load existing prediction pipeline
        prediction_pipeline = PredictPipeline()

        # Generate prediction
        prediction = prediction_pipeline.predict(features)

        price = float(prediction[0])

        return (
            f"Estimated diamond price: {price:,.2f}. "
            "This is the output of the trained ML model. "
            "The original currency has not been verified."
        )

    except Exception as error:

        return f"Prediction failed: {str(error)}"


# Register the available tools
diamond_tools = [estimate_diamond_price]
