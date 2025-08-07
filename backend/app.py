from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.get_json()

    age = int(data.get('age', 0))
    income = int(data.get('income', 0))
    has_car = data.get('has_car', False)
    has_house = data.get('has_house', False)
    has_dependents = data.get('has_dependents', False)

    recommendations = []

    if age < 26 and has_car:
        recommendations.append("Auto Insurance")
    if has_house:
        recommendations.append("Home Insurance")
    if has_dependents:
        recommendations.append("Life Insurance")
    if income > 0:
        recommendations.append("Disability Insurance")

    return jsonify({"recommendations": recommendations})

if __name__ == '__main__':
    app.run(debug=True)
