from flask import Flask, request
import os

app = Flask(__name__)

DATA_DIR = os.path.join(os.getcwd(), "Test")
os.makedirs(DATA_DIR, exist_ok=True)

@app.route("/")
def test_api():
    return "API is working normally"

@app.route("/post", methods=["POST"])
def post_gesture():
    csv_data = request.form.get("value")
    file_name = request.form.get("fileName")

    if not csv_data:
        return "No data received", 400

    if not file_name:
        return "Missing fileName parameter", 400

    file_path = os.path.join(DATA_DIR, file_name)

    write_csv(file_path, csv_data)

    print(f"Saved gesture to {file_path}")
    return "Gesture recorded successfully!"

def write_csv(file_path, csv_string):
    new_file = not os.path.exists(file_path)

    with open(file_path, "a") as f:
        f.write(csv_string)  # write Android-generated CSV rows

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
