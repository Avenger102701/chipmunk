# Import the Flask class from the flask library
from flask import Flask

# Create an instance of the Flask class.
app = Flask(__name__)

# Define a route for the root URL
@app.route('/')
def home():
    return '<h1>Hello, World!</h1>'

if __name__ == '__main__':
    app.run(debug=True)
