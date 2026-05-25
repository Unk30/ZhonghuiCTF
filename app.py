import sqlite3
import hashlib
import os
from flask import Flask, render_template, request, session, redirect, url_for
from flask_dance.contrib.github import make_github_blueprint, github
from flask_dance.consumer import oauth_authorized

os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"
app = Flask(__name__)

app.secret_key = "supersecretkey"

github_blueprint = make_github_blueprint(
    client_id="Ov23liUjEbdMnhM8Drlw",
    client_secret="8198ccf0f5504684c05ceefb5798c4457be0e73b",
    redirect_url="/challenge/1-1"
)

app.register_blueprint(github_blueprint, url_prefix="/login")

@oauth_authorized.connect_via(github_blueprint)
def github_logged_in(blueprint, token):
    account_info = blueprint.session.get("/user")
    if account_info.ok:
        account_info_json = account_info.json()
        gh_username = account_info_json.get("login")
        gh_id = str(account_info_json.get("id"))
        gh_email = account_info_json.get("email") or f"{gh_username}@github.com"
        
        session['logged_in'] = True
        session['username'] = gh_username

        connection = sqlite3.connect("database/ctf.db")
        cursor = connection.cursor()
        cursor.execute("SELECT id, solved_challenges FROM users WHERE username = ?", (gh_username,))
        user = cursor.fetchone()
        
        if user:
            session['user_id'] = user[0]
            session['solved'] = user[1].split(",") if user[1] else []
        else:
            cursor.execute(
                "INSERT INTO users (github_id, username, score, solved_challenges, email) VALUES (?, ?, 0, '', ?)",
                (gh_id, gh_username, gh_email)
            )
            connection.commit()
            session['user_id'] = cursor.lastrowid
            session['solved'] = []
            
        connection.close()
        session.modified = True 
        
        # --- ADD THIS RETURN STATEMENT ---
        # Returning an explicit redirect response here forces Flask-Dance to 
        # save the session data to cookies instantly without dropping any variables.
        return redirect(url_for('show_challenge', challenge_id='1-1'))
        
challenge_order = [
    "1-1",
    "1-2",
    "1-3",
    "1-4",
    "1-5",
    "2-1",
    "2-2",
    "2-3",
    "2-4",
    "2-5",
    "3-1",
    "3-2"
]
def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def get_challenges():

    connection = sqlite3.connect("database/ctf.db")

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM challenges")

    challenges_data = cursor.fetchall()

    connection.close()

    challenges = {}

    for row in challenges_data:

        challenge_id, title, category, points, description, flag = row

        challenges[challenge_id] = {
            "title": title,
            "category": category,
            "points": points,
            "flag": flag,
            "description": description
        }

    return challenges

@app.route("/")
def home():
    return redirect(url_for('show_challenge', challenge_id='1-1'))
    

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        hashed = hash_password(password)
        
        connection = sqlite3.connect("database/ctf.db")
        cursor = connection.cursor()
        cursor.execute("SELECT id, username FROM users WHERE email = ? AND password = ?", (email, hashed))
        user = cursor.fetchone()
        connection.close()
        
        if user:
            session['logged_in'] = True
            session['user_id'] = user[0]
            session['username'] = user[1]
            
            # --- ADD THIS: Pull progress from DB ---
            connection = sqlite3.connect("database/ctf.db")
            cursor = connection.cursor()
            cursor.execute("SELECT solved_challenges FROM users WHERE id = ?", (user[0],))
            row = cursor.fetchone()
            connection.close()
            
            # If they have progress, convert string back to a list. Otherwise, empty list.
            if row and row[0]:
                session["solved"] = row[0].split(",")
            else:
                session["solved"] = []
                
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Invalid email or password.")

    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        hashed = hash_password(password)
        
        try:
            connection = sqlite3.connect("database/ctf.db")
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO users (username, email, password, total_score) VALUES (?, ?, ?, 0)",
                (username, email, hashed)
            )
            connection.commit()
            connection.close()
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            return render_template('signup.html', error="Username or Email already exists.")
            
    return render_template('signup.html')

@app.route('/forget-password', methods=['GET', 'POST'])
def forget_password():
    if request.method == 'POST':
        email = request.form.get('email')
        
        connection = sqlite3.connect("database/ctf.db")
        cursor = connection.cursor()
        cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        connection.close()
        
        if user:
            return render_template('forgetpassword.html', message="Reset token link dispatched successfully.")
        else:
            return render_template('forgetpassword.html', error="Email address not found.")
            
    return render_template('forgetpassword.html')

@app.route('/logout')
def logout():
    if session.get('logged_in') and session.get('user_id'):
        user_id = session['user_id']
        try:
            connection = sqlite3.connect("database/ctf.db")
            cursor = connection.cursor()
            # FIX: Changed total_score = 0 to score = 0
            cursor.execute(
                session.clear(), # Clear session data first
            )
            connection.commit()
            connection.close()
        except Exception as e:
            print(f"Error resetting database on logout: {e}")

    session.clear() # Clears out all browser tracking seamlessly
    return redirect(url_for('show_challenge', challenge_id='1-1'))

@app.route("/challenge/<challenge_id>", methods=["GET", "POST"])
def show_challenge(challenge_id):
    # Load latest challenges from database
    challenges = get_challenges()
    challenge = challenges.get(str(challenge_id))

    if not challenge:
        return "Challenge not found"

    # --- FIX START: Sync browser memory with true database records ---
    if session.get('logged_in') and session.get('user_id'):
        # If user is logged in, pull their live status directly out of the DB row
        connection = sqlite3.connect("database/ctf.db")
        cursor = connection.cursor()
        cursor.execute("SELECT solved_challenges FROM users WHERE id = ?", (session['user_id'],))
        row = cursor.fetchone()
        connection.close()

        if row and row[0]:
            # Turn their stored string (e.g. "1-1,1-2") back into a clean list
            session["solved"] = row[0].split(",")
        else:
            session["solved"] = []
    else:
        # If they are just an anonymous guest user, provide an empty list if missing
        if "solved" not in session:
            session["solved"] = []
    # --- FIX END ---

    message = ""
    solved = False

    # Current challenge position
    current_index = challenge_order.index(str(challenge_id))

    previous_id = None
    next_id = None

    # Previous challenge
    if current_index > 0:
        previous_id = challenge_order[current_index - 1]

    # Next challenge
    if current_index < len(challenge_order) - 1:
        next_id = challenge_order[current_index + 1]

    # Handle flag submission
    if request.method == "POST":
        submitted_flag = request.form.get("flag")

        if submitted_flag == challenge["flag"]:
            message = "✅ Correct Flag!"
            solved = True

            solved_list = session.get("solved", [])
            if challenge_id not in solved_list:
                solved_list.append(challenge_id)
                session["solved"] = solved_list
                session.modified = True
                
                # If user is logged in, write it straight to the DB permanently
                if session.get('logged_in') and session.get('user_id'):
                    user_id = session['user_id']
                    
                    new_total_score = 0
                    for solved_id in solved_list:
                        sc = challenges.get(solved_id)
                        if sc:
                            new_total_score += sc["points"]
                    
                    solved_str = ",".join(solved_list)
                    
                    connection = sqlite3.connect("database/ctf.db")
                    cursor = connection.cursor()
                    
                    cursor.execute(
                        "UPDATE users SET solved_challenges = ?, score = ? WHERE id = ?",
                        (solved_str, new_total_score, user_id)
                    )
                    connection.commit()
                    connection.close()
        else:
            message = "❌ Wrong Flag!"

    # Keep solved state after refresh
    if challenge_id in session["solved"]:
        solved = True
        
    total_score = 0
    for solved_id in session["solved"]:
        solved_challenge = challenges.get(solved_id)
        if solved_challenge:
            total_score += solved_challenge["points"]

    return render_template(
        "index.html",
        challenge=challenge,
        message=message,
        solved=solved,
        previous_id=previous_id,
        next_id=next_id,
        challenge_order=challenge_order,
        total_score=total_score
    )
if __name__ == "__main__":
    app.run(debug=True)