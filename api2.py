
import requests

# This function will pass your text to the machine learning model
# and return the full list of results (all demos/models returned)
def classify(text):
    key = "7c904390-5f5a-11f0-956b-8fce67ed1d2b19815531-417e-40ba-9489-5682001f3a0a"
    url = "https://machinelearningforkids.co.uk/api/scratch/"+ key + "/classify"

    response = requests.get(url, params={ "data" : text })

    if response.ok:
        responseData = response.json()
        return responseData
    else:
        response.raise_for_status()


# CHANGE THIS to something you want your machine learning model to classify
demos = classify("The text that you want to test")

# Imprime todos los modelos/demos que devuelve la API
print("Modelos/demos devueltos:")
for i, demo in enumerate(demos):
    print(f"{i+1}. class_name: {demo.get('class_name')}, confidence: {demo.get('confidence')}%")