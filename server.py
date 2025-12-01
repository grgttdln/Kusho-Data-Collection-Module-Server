from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/')
def test_api():
    return 'API is working normally'

@app.route('/post', methods=["POST"])
def post_gesture():
    value = request.form['value']
    file_num = request.form['fileNum']
    write_file(value)
    print(f"Received gesture data: {value}")
    return "Gesture recorded successfully!"

def write_file(data):
    save_path = os.path.join(os.getcwd(), "Data")  # Data folder in current directory
    os.makedirs(save_path, exist_ok=True)          # ensure it exists
    file_name = "gesture_a.csv"
    file_path = os.path.join(save_path, file_name)
    
    # Check if file is new (doesn't exist or is empty)
    file_is_new = not os.path.exists(file_path) or os.path.getsize(file_path) == 0
    
    # Get the last timestamp from the file
    last_timestamp = 0
    if not file_is_new:
        with open(file_path, "r") as f:
            lines = f.readlines()
            if len(lines) > 1:  # More than just the header
                last_line = lines[-1].strip()
                if last_line:
                    last_timestamp = int(last_line.split(',')[0])
    
    with open(file_path, "a") as f:
        # Write header if file is new
        if file_is_new:
            f.write("Timestamp,Ax,Ay,Az,Gx,Gy,Gz\n")
        
        # Parse the data and convert to CSV format
        # Expected format: "ACC: x = 0.54   y = 0.77   z = 8.95\nGYRO: x = -0.05   y = -0.09   z = 0.04"
        lines = data.strip().split('\n')
        acc_data = None
        gyro_data = None
        
        for line in lines:
            if line.startswith('ACC:'):
                # Parse ACC line
                parts = line.replace('ACC:', '').strip().split()
                acc_data = [parts[2], parts[5], parts[8]]  # x, y, z values
            elif line.startswith('GYRO:'):
                # Parse GYRO line
                parts = line.replace('GYRO:', '').strip().split()
                gyro_data = [parts[2], parts[5], parts[8]]  # x, y, z values
        
        # Write as CSV if we have both ACC and GYRO data
        if acc_data and gyro_data:
            timestamp = last_timestamp + 1  # Increment from last timestamp
            csv_line = f"{timestamp},{acc_data[0]},{acc_data[1]},{acc_data[2]},{gyro_data[0]},{gyro_data[1]},{gyro_data[2]}\n"
            f.write(csv_line)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
