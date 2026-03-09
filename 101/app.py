# Imports
from flask import Flask, request

# App definition
app = Flask(__name__)

# App routes
@app.route('/')
def index():
    return "Hello World!"

# App run
if __name__ == "__main__":
    app.run(debug=True)
