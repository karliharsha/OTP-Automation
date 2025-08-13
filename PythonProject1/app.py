from flask import Flask, render_template, request, redirect, session, flash
from dotenv import load_dotenv
import smtplib
import random
import os

load_dotenv()  # Load environment variables from .env

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Needed for session

# Use environment variables for Gmail credentials
EMAIL_ADDRESS = os.getenv('EMAIL_ADDRESS')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')



# In-memory store for OTP (not for production)
otp_store = {}


@app.route('/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        # Generate OTP
        otp = str(random.randint(100000, 999999))
        otp_store[email] = otp

        # Send OTP via email
        with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            subject = 'Your OTP Code'
            body = f'Hello {name},\n\nYour OTP is: {otp}'
            msg = f'Subject: {subject}\n\n{body}'
            smtp.sendmail(EMAIL_ADDRESS, email, msg)

        session['email'] = email
        flash('OTP sent to your email.', 'info')
        return redirect('/verify')

    return render_template('register.html')


@app.route('/verify', methods=['GET', 'POST'])
def verify():
    email = session.get('email')
    if not email:
        return redirect('/')

    if request.method == 'POST':
        user_otp = request.form['otp']
        actual_otp = otp_store.get(email)

        if user_otp == actual_otp:
            flash('Registration successful!', 'success')
            otp_store.pop(email, None)
            return redirect('/')
        else:
            flash('Invalid OTP. Please try again.', 'danger')

    return render_template('verify.html')


if __name__ == '__main__':
    app.run(debug=True)
