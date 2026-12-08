from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return "<h1>Este es mi primer hola mundo en flask</h1> "
    if __name__ == '__main__':
        app.run(debug=True, port=5001)