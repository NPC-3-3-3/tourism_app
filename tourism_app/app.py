from flask import Flask, render_template, request, redirect, url_for, session
from backend.login import login
from backend.signup import signup
import pandas as pd

app = Flask(__name__, template_folder="frontend", static_folder="static")
app.secret_key = "tourism_secret_key"  # needed for session management


# ---------------------- ROUTES ----------------------

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/signup')
def signup_page():
    return render_template('signup.html')


@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('home'))
    return render_template('dashboard.html')


@app.route('/travel_data')
def travel_data():
    """Show tourism dataset and top recommendations."""
    if 'user' not in session:
        return redirect(url_for('home'))

    # Load data
    df = pd.read_csv("data/attractions.csv")
    df.columns = [col.strip() for col in df.columns]

    # Sort and get top 3 recommended places
    top_places = df.sort_values(by="Google review rating", ascending=False).head(3).to_dict(orient="records")
    data = df.to_dict(orient="records")

    return render_template("travel_data.html", data=data, suggestions=top_places)


@app.route('/login', methods=['POST'])
def handle_login():
    email = request.form['email']
    password = request.form['password']

    if login(email, password):
        session['user'] = email
        return redirect(url_for('dashboard'))
    else:
        return """
        <h3 style='color:red;'>❌ Invalid credentials!</h3>
        <a href='/'>Try again</a>
        """


@app.route('/signup', methods=['POST'])
def handle_signup():
    name = request.form['name']
    email = request.form['email']
    password = request.form['password']

    if signup(name, email, password):
        return redirect(url_for('home'))
    else:
        return """
        <h3 style='color:red;'>❌ Signup failed. Try again!</h3>
        <a href='/signup'>Back</a>
        """


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))


# ---------------------- MAIN ----------------------
if __name__ == "__main__":
    app.run(debug=True)
