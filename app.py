from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if request.method == "POST":
        
        age = int(request.form["age"])
        bmi_category = request.form["BMI_Category"]   
        gender = request.form["gender"]              
        smoker = request.form["smoker"]              
        region = request.form["region"]         

        
        input_data = pd.DataFrame([[age, bmi_category, gender, smoker, region]],
                                  columns=["Age", "BMI_Category", "Gender", "Smoking_Status", "Region"])

        
        input_data = pd.get_dummies(input_data, drop_first=True)

        # Align with training columns
        model_columns = model.feature_names_in_
        input_data = input_data.reindex(columns=model_columns, fill_value=0)  #chatgpt

        # Predict
        prediction = model.predict(input_data)[0]
        return render_template("index.html", prediction_text=f"Predicted Annual Premium: ₹{prediction:.2f}")

if __name__ == "__main__":
    app.run(debug=True)