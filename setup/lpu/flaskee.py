from flask import Flask
app = Flask(__name__)
@app.route("/")
def hello_world():
    return"hellow_world"
@app.route("/a")
def welcome():
    return " welcome to flask"

@app.route("/reg")
def Registration():
    name=input("enter your name")
    print(name)
    return(name)

if __name__ == "__main__":
    app.run(debug=True)
