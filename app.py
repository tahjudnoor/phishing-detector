from flask import Flask, request, render_template_string
import pickle
from extract_features import extract_features

app = Flask(__name__)

# Load the trained model
with open("phishing_model.pkl", "rb") as f:
    model = pickle.load(f)

# HTML template
html_template = '''
<!DOCTYPE html>
<html>
<head><title>Phishing Detector</title></head>
<body>
    <h2>🔍 Check if a URL is Phishing</h2>
    <form method="post">
        Enter URL: <input name="url" size="50">
        <button type="submit">Check</button>
    </form>
    {% if result %}<h3>Result: {{ result }}</h3>{% endif %}
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        url = request.form['url']
        features = extract_features(url)
        prediction = model.predict([features])[0]
        result = "❌ Phishing Website" if prediction == 1 else "✅ Safe Website"
    return render_template_string(html_template, result=result)

if __name__ == '__main__':
    app.run(debug=True)
