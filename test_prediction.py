
from src.pipelines.prediction_pipeline import CustomData, PredictPipeline

pipeline = PredictPipeline()

# Test input 1
diamond_1 = CustomData(
    carat=0.30,
    depth=60.0,
    table=55.0,
    x=4.3,
    y=4.3,
    z=2.6,
    cut="Ideal",
    color="D",
    clarity="IF"
)

# Test input 2 - significantly different diamond
diamond_2 = CustomData(
    carat=2.00,
    depth=65.0,
    table=60.0,
    x=8.2,
    y=8.2,
    z=5.3,
    cut="Fair",
    color="J",
    clarity="I1"
)

features_1 = diamond_1.get_data_as_dataframe()
features_2 = diamond_2.get_data_as_dataframe()

print("\nFIRST DIAMOND INPUT:")
print(features_1)

print("\nSECOND DIAMOND INPUT:")
print(features_2)

prediction_1 = pipeline.predict(features_1)
prediction_2 = pipeline.predict(features_2)

print("\nFIRST PREDICTION:", prediction_1[0])
print("SECOND PREDICTION:", prediction_2[0])
