from flask import Flask, render_template, request
import datamodel
import attendenceSystem

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/capture", methods=["POST"])
def capture():
    name = request.form["name"]
    roll = request.form["roll"]
    datamodel.capture_images(name, roll)
    return "Images Captured Successfully"

@app.route("/train")
def train():
    datamodel.train_model()
    return "Model Trained Successfully"

@app.route("/mark")
def mark():
    attendenceSystem.mark_attendance()
    return "Attendance Marked Successfully"

if __name__ == "__main__":
    app.run(debug=True)
