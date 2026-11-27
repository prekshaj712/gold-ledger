
from flask import Flask, render_template

# Create Flask application
app = Flask(__name__)

# Homepage route
@app.route("/")
def home():
    return render_template("index.html")

# Run the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
