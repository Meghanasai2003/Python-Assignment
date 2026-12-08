from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Python Flask Application</title>
    </head>
    <body style="text-align:center; font-family:Arial;
                 background-color:#f0f8ff; padding:50px;">
        <h1>Welcome to Python Flask Application</h1>
        <h2>DevOps - Python Assignment</h2>
        <p>Flask Web Application is running successfully!</p>
        <p>Assignment L5 Completed</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run()
