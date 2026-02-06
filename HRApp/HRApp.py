from flask import Flask
app=Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to the HR Page</h1>"

@app.route("/index")
def index():
    return "<h1>Welcome to HR Page for the Softronix IT Training...</h1>"



if __name__ == "__main__":
    app.run(debug=True)


