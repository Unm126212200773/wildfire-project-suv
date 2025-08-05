from flask import Flask, url_for, render_template, redirect, request
import tensorflow as tf
from tensorflow import keras
import cv2
import numpy as np
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploader/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
SIZE = 24

# Email configuration
EMAIL_ADDRESS = 'farmingorganic32@gmail.com'  # Replace with your email
EMAIL_PASSWORD = 'lpakghquraeqvpsq'  # Replace with your email password
TO_EMAIL = 'akwizwiz@gmail.com'  # Replace with recipient's email

def send_email(subject, body):
    """Function to send an email with the specified subject and body."""
    msg = MIMEMultipart()
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = TO_EMAIL
    msg['Subject'] = subject

    msg.attach(MIMEText(body, 'plain'))

    # Send the email
    with smtplib.SMTP('smtp.gmail.com', 587) as server:
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        text = msg.as_string()
        server.sendmail(EMAIL_ADDRESS, TO_EMAIL, text)
    print('Email sent successfully.')

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/upload', methods=['POST', 'GET'])
def Upload():
    if request.method == 'POST':
        file = request.files['image']
        print(file)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], '1.png'))

        model = keras.models.load_model(r'model\fire.h5')
        categories = ['fire', 'nofire']
        nimage = cv2.imread(r"static\uploader\1.png", cv2.IMREAD_GRAYSCALE)
        image = cv2.resize(nimage, (SIZE, SIZE))
        image = image / 255.0
        prediction = model.predict(np.array(image).reshape(-1, SIZE, SIZE, 1))
        pclass = np.argmax(prediction)
        pValue = "Predict: {0}".format(categories[int(pclass)])
        print(pValue)

        # If the prediction is 'fire', send an email
        if categories[int(pclass)] == 'fire':
            subject = "Fire Detected"
            body = "A fire has been detected by the model. Please take immediate action."
            send_email(subject, body)

        print('success')
        return render_template('result.html', value=pValue)

    return render_template('index.html')

if __name__ == "__main__":
    app.run(debug=False)
