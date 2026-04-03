import os
import re
from flask import Flask, render_template, request, redirect, url_for, session, flash
from db import init_db, add_user, verify_user, update_password
from models.predict import get_top3
from explainability.lime_explainer import explain_predictions
from fertilizer.fertilizer_rules import get_fertilizer
from crop_info import CROP_IMAGES, CROP_ROTATION, CROP_MARKET_STATUS, CROP_MARKET_WEIGHTS
from crop_lifecycle_data import CROP_LIFECYCLE_PLAN
from explainability.risk_assessment import evaluate_environmental_risks
from models.yield_simulator import calculate_yield_and_revenue

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "../frontend/templates"),
    static_folder=os.path.join(BASE_DIR, "../frontend/static")
)
app.secret_key = 'super_secret_crop_key_123'  # Needed for session management

# Initialize DB
init_db()

@app.route('/')
def home():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return render_template("index.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if verify_user(username, password):
            session['user'] = username
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    return render_template("login.html")

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        phone_number = request.form.get('phone_number', '').strip()
        email = request.form.get('email', '').strip()
        gender = request.form.get('gender', '').strip()
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        # Server-side validations
        if not re.match(r"^[A-Za-z]+$", first_name) or len(first_name) > 50:
            flash("Invalid first name. Letters only, max 50 characters.", "error")
            return render_template("register.html")
        if not re.match(r"^[A-Za-z]+$", last_name) or len(last_name) > 50:
            flash("Invalid last name. Letters only, max 50 characters.", "error")
            return render_template("register.html")
        if not re.match(r"^\+91[0-9]{10}$", phone_number):
            flash("Invalid phone number. Must be in +91 format with 10 digits (e.g., +919876543210).", "error")
            return render_template("register.html")
        if not re.match(r"(^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$)", email):
            flash("Invalid email format.", "error")
            return render_template("register.html")
        if gender not in ["Male", "Female", "Other"]:
            flash("Please select a valid gender.", "error")
            return render_template("register.html")
        if not re.match(r"^[A-Za-z0-9_]{3,30}$", username):
            flash("Username must be 3-30 characters alphanumeric.", "error")
            return render_template("register.html")
        if len(password) < 8:
            flash("Password must be at least 8 characters long.", "error")
            return render_template("register.html")

        if add_user(first_name, last_name, phone_number, email, gender, username, password):
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        else:
            flash('Username or email already exists', 'error')
    return render_template("register.html")

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('home'))

@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        username   = request.form.get('username', '').strip()
        new_pass   = request.form.get('new_password', '')
        confirm    = request.form.get('confirm_password', '')

        if not username:
            flash('Please enter your username.', 'error')
        elif len(new_pass) < 8:
            flash('New password must be at least 8 characters.', 'error')
        elif new_pass != confirm:
            flash('Passwords do not match.', 'error')
        else:
            if update_password(username, new_pass):
                flash('Password updated successfully! Please log in.', 'success')
                return redirect(url_for('login'))
            else:
                flash('Username not found. Please check and try again.', 'error')
    return render_template('forgot_password.html')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template("form.html", username=session['user'])

@app.route("/predict", methods=["POST"])
def predict():
    if 'user' not in session:
        return redirect(url_for('login'))
        
    try:
        N = float(request.form["N"])
        P = float(request.form["P"])
        K = float(request.form["K"])
        temperature = float(request.form["temperature"])
        humidity = float(request.form["humidity"])
        ph = float(request.form["ph"])
        rainfall = float(request.form["rainfall"])
        farm_area = float(request.form.get("farm_area", 1.0))
    except ValueError:
        flash('Please enter valid numerical values for all fields.', 'error')
        return redirect(url_for('dashboard'))

    input_data = [N, P, K, temperature, humidity, ph, rainfall]

    # Risk Assessment
    risk_alerts = evaluate_environmental_risks(N, P, K, temperature, humidity, ph, rainfall)

    # Predict
    predictions = get_top3(input_data)

    # Fertilizer recommendation
    fertilizers = get_fertilizer(N, P, K)

    # LIME Explainability for top 3
    explanations = explain_predictions(input_data, top_n=3)
    
    crop_data_list = []
    for crop, prob in predictions:
        exp_rules = explanations.get(crop, [])
        
        pos_rules = [rule for rule, weight in exp_rules if weight > 0][:2]
        if pos_rules:
            lime_text = f"The primary reasons for recommending {crop.capitalize()} are its strong alignment with: {', '.join(pos_rules)}."
        else:
            lime_text = f"Overall conditions are favorable for {crop.capitalize()}."
            
        # Get and personalize the lifecycle plan
        raw_plan = CROP_LIFECYCLE_PLAN.get(crop, {})
        personalized_plan = {}
        for stage, text in raw_plan.items():
            try:
                personalized_plan[stage] = text.format(
                    N=int(N), P=int(P), K=int(K), 
                    rainfall=int(rainfall), pH=round(ph, 1)
                )
            except KeyError:
                personalized_plan[stage] = text
                
        # Yield Calculation
        yield_sim = calculate_yield_and_revenue(crop, farm_area, float(prob))
                
        crop_data_list.append({
            "name": crop,
            "probability": round(prob * 100, 1),
            "image": CROP_IMAGES.get(crop, "https://images.unsplash.com/photo-1595841696677-6489ff3f8cd1?auto=format&fit=crop&w=800&q=80"),
            "rotation": CROP_ROTATION.get(crop, "Consider a leguminous crop to restore soil health."),
            "lime_rules": exp_rules,
            "lime_text": lime_text,
            "fertilizers": fertilizers,
            "market_status": CROP_MARKET_STATUS.get(crop, "Stable market demand expected."),
            "market_weight": CROP_MARKET_WEIGHTS.get(crop, 1.0),
            "lifecycle_plan": personalized_plan,
            "yield_data": yield_sim
        })

    return render_template("result.html",
                           crop_data_list=crop_data_list,
                           risk_alerts=risk_alerts,
                           username=session['user'])

if __name__ == "__main__":
    app.run(debug=True)