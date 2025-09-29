from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load the model
model = pickle.load(open('Model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

# @app.route('/predict', methods=['POST'])
# def predict():
#     if request.method == 'POST':
#         name = request.form['name']
#         company = request.form['company']
#         year = int(request.form['year'])
#         kms_driven = int(request.form['kms_driven'])
#         fuel_type = request.form['fuel_type']

#         input_df = pd.DataFrame([[name, company, year, kms_driven, fuel_type]],
#                                 columns=['name', 'company', 'year', 'kms_driven', 'fuel_type'])

#         test = pd.DataFrame([['Maruti Suzuki Swift','Maruti', 2019, 100, 'Petrol']],
#                           columns=['name','company','year','kms_driven','fuel_type']))
        
#         prediction = model.predict(test)[0]
#         prediction = round(prediction, 2)

#         return render_template('index.html', prediction_text=f"Estimated Price: ₹{prediction:,}")

# @app.route('/predict', methods=['POST'])
# def predict():
#     if request.method == 'POST':
#         # Hardcoded test data
#         test = pd.DataFrame([['Maruti Suzuki Swift', 'Maruti', 2019, 100, 'Petrol']],
#                             columns=['name', 'company', 'year', 'kms_driven', 'fuel_type'])

#         # Make prediction
#         prediction = model.predict(test)[0]
#         prediction = round(prediction, 2)

#         return render_template('index.html', prediction_text=f"Estimated Price: ₹{prediction:,}")

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        test = pd.DataFrame([['Maruti Suzuki Swift','Maruti', 2019, 100, 'Petrol']],
                            columns=['name','company','year','kms_driven','fuel_type'])

        print("Incoming data:\n", test)

        try:
            print("Model structure:", model)
            prediction = model.predict(test)[0]
            prediction = round(prediction, 2)
            print("Prediction:", prediction)
        except Exception as e:
            print("Prediction Error:", e)
            prediction = "Error"

        return render_template('index.html', prediction_text=f"Estimated Price: ₹{prediction}")



if __name__ == "__main__":
    app.run(debug=True)
