import joblib # for downloading and loading the object
import numpy as np
from preprocess import preprocess # 1st is file name and next is the fn
from flask import Flask, request, jsonify # for deployment

app = Flask(__name__)

model = joblib.load('model.joblib') # Loading the saved model
vectorizer = joblib.load("vectorizer.joblib") # Loading the saved tf-tdf vect

@app.route('/predict', methods=['POST']) # whenever user POSTs data to'/predict', call this function
def predict():
    data = request.get_json() # reading the income JSON data
    reviews = data['reviews'] # extract the review from the dictionary
    process_review = preprocess (reviews) # preprocess the review posted

    process_review=vectorizer.transform([process_review]) # Extract features from the review

    prediction = model.predict(process_review) # predict the sentiment

    return jsonify({"prediction":"positive" if prediction[0]== "1" else "negative"}) # op the sentiment. jsonify is used to convert python dict to JSON object
    

@app.route('/health', methods=['GET']) # used to check if the server is running It'll op {'status':'ok'} if server is running

def health():
    return jsonify({'status':"ok"})

if __name__ == "__main__" :
# app.run(debug=True, host="0.0.0.0", port=5000) # Host: 0.0.0.0 means any computer can connect to this host
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT",5000)))

