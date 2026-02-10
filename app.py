from flask import Flask, render_template, request, jsonify
import nltk
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Sample FAQ Data (You can customize)
faq_data = {
    "What is your return policy?": "You can return the product within 30 days of purchase.",
    "How can I track my order?": "You can track your order using the tracking link sent to your email.",
    "Do you offer international shipping?": "Yes, we ship to over 50 countries worldwide.",
    "How do I contact customer support?": "You can contact support via email or call our helpline number.",
    "What payment methods are accepted?": "We accept credit cards, debit cards, and UPI payments."
}

questions = list(faq_data.keys())
answers = list(faq_data.values())

# Preprocess Function
def preprocess(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    tokens = word_tokenize(text)
    filtered = [word for word in tokens if word not in stopwords.words('english')]
    return " ".join(filtered)

processed_questions = [preprocess(q) for q in questions]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(processed_questions)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]
    processed_input = preprocess(user_input)
    input_vector = vectorizer.transform([processed_input])

    similarity = cosine_similarity(input_vector, X)
    best_match_index = similarity.argmax()

    if similarity[0][best_match_index] < 0.3:
        return jsonify({"response": "Sorry, I couldn't understand your question."})

    return jsonify({"response": answers[best_match_index]})

if __name__ == "__main__":
    app.run(debug=True)