from flask import Flask, render_template, request, Response, jsonify
import cv2
import threading
import time
from detection import main

app = Flask(__name__)

# Global Variables
selected_site = None              
cap = None
lock = threading.Lock()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        return render_template('register.html', success=True)
    return render_template('register.html')


@app.route('/webcam')
def webcam():
    global selected_site
    site_name = request.args.get('site_name')
    if site_name:
        selected_site = site_name
        return render_template('webcam.html', site_name=site_name)
    return redirect('/')

@app.route('/video_feed')
def video_feed():
    return Response(main(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/open_webcam', methods=['POST'])
def open_webcam():
    global cap, lock

    with lock:
        if cap is not None:
            cap.release()

        # Use DirectShow for better compatibility on Windows
        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

        if not cap.isOpened():
            return jsonify({"status": "Error: Cannot access the camera!"}), 500
        else:
            print("✅ Camera accessed successfully!")
    return jsonify({"status": "Webcam opened successfully!"})


@app.route('/close_webcam', methods=['POST'])
def close_webcam():
    global cap, lock
    with lock:
        if cap is not None:
            cap.release()
            cap = None
    return jsonify({"status": "Webcam closed!"})


if __name__ == '__main__':
    app.run(debug=True)
