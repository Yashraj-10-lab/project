import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pickle

# Load dataset
data = pd.read_csv("student_data.csv")

# Combine skills + interests into a single feature
data["features_text"] = data["Skills"] + " " + data["Interests"]

# Vectorize text data
vectorizer = CountVectorizer()
X_text = vectorizer.fit_transform(data["features_text"])

# Numeric features
X_numeric = data[["AptitudeScore", "ProblemSolvingScore", "CGPA"]].values

# Combine text + numeric features
import scipy
X = scipy.sparse.hstack([X_text, X_numeric])

y = data["RecommendedCourse"]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train RandomForest (better than Naive Bayes for mixed data)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print("✅ Accuracy:", accuracy_score(y_test, y_pred))

# Save model + vectorizer
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("✅ Model trained and saved!")
