from flask import Flask, request, jsonify
import pickle
import scipy

# Load model & vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

app = Flask(__name__)

# Example explanation mapping (customize based on your courses)
course_explanations = {
    "Deep Learning": "Your strong coding skills and interest in AI make Deep Learning suitable for you.",
    "Data Science": "Your analytical skills and interest in data align well with Data Science.",
    "AI Ethics": "Your CGPA and problem-solving indicate you can handle AI Ethics challenges.",
    "Robotics": "Your aptitude and problem-solving skills match Robotics courses."
}

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    skills = data["skills"]
    interests = data["interests"]
    aptitude = data["aptitude"]
    problem_solving = data["problem_solving"]
    cgpa = data["cgpa"]

    # Combine text features
    features_text = skills + " " + interests
    features_vec = vectorizer.transform([features_text])

    # Combine numeric features
    numeric_features = [[aptitude, problem_solving, cgpa]]
    final_features = scipy.sparse.hstack([features_vec, numeric_features])

    # Make prediction
    prediction = model.predict(final_features)[0]

    # Get explanation
    explanation = course_explanations.get(prediction, "Recommended based on your skills and aptitude.")

    return jsonify({
        "RecommendedCourse": prediction,
        "Explanation": explanation
    })

if __name__ == "__main__":
    app.run(debug=True)
