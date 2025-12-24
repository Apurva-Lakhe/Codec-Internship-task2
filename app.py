from flask import Flask, render_template_string, request
from textblob import TextBlob

app = Flask(__name__)

# --- HTML Design (Fixed the bug here) ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Sentiment Analyzer</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; background-color: #f0f2f5; }
        h1 { color: #2c3e50; text-align: center; }
        textarea { width: 100%; height: 100px; padding: 10px; margin-bottom: 10px; border-radius: 8px; border: 1px solid #ccc; font-family: inherit; }
        button { width: 100%; padding: 12px; background-color: #007bff; color: white; border: none; border-radius: 8px; cursor: pointer; font-size: 16px; transition: 0.3s; }
        button:hover { background-color: #0056b3; }
        .result { margin-top: 20px; padding: 20px; background: white; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); text-align: center; }
        .Positive { color: #28a745; font-weight: bold; font-size: 1.2em; }
        .Negative { color: #dc3545; font-weight: bold; font-size: 1.2em; }
        .Neutral { color: #ffc107; font-weight: bold; font-size: 1.2em; }
    </style>
</head>
<body>
    <h1>🧠 Sentiment Analyzer</h1>
    <p style="text-align:center; color:#666;">Enter text to detect emotions (Positive, Negative, or Neutral)</p>
    
    <form method="POST">
        <textarea name="user_text" placeholder="Type something here... (e.g., 'I am so happy today!')" required></textarea>
        <button type="submit">Analyze</button>
    </form>

    {% if result %}
    <div class="result">
        <h3>Result</h3>
        <p>You said: "<i>{{ text }}</i>"</p>
        <p>Sentiment: <span class="{{ result.label }}">{{ result.label }}</span></p>
        <p>Score: {{ result.score }}</p>
    </div>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    user_text = ""
    
    if request.method == "POST":
        user_text = request.form.get("user_text")
        if user_text:
            blob = TextBlob(user_text)
            polarity = blob.sentiment.polarity
            
            if polarity > 0.1:
                label = "Positive"
            elif polarity < -0.1:
                label = "Negative"
            else:
                label = "Neutral"
                
            result = {"label": label, "score": round(polarity, 2)}

    return render_template_string(HTML_TEMPLATE, result=result, text=user_text)

if __name__ == "__main__":
    app.run(debug=True)