import sqlite3, re, html
from flask import Flask, request, render_template_string, abort
from flask_login import LoginManager, UserMixin, login_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'change-in-prod'
login_manager = LoginManager(app)

def get_db():
    return sqlite3.connect('safevault.db')

class User(UserMixin):
    def __init__(self, id, username, role):
        self.id, self.username, self.role = id, username, role

@login_manager.user_loader
def load_user(user_id):
    db = get_db()
    row = db.execute("SELECT id, username, role FROM users WHERE id=?", (user_id,)).fetchone()
    return User(*row) if row else None

def require_role(*roles):
    def decorator(f):
        @login_required
        def wrapper(*args, **kwargs):
            if current_user.role not in roles:
                abort(403)
            return f(*args, **kwargs)
        wrapper.__name__ = f.__name__
        return wrapper
    return decorator

# SECURE: Input Validation (Copilot-generated)
def validate_input(username, password):
    if not re.match(r'^[A-Za-z0-9_]{3,32}$', username or ''):
        return False, "Invalid username format"
    if len(password or '') < 10:
        return False, "Password too short"
    return True, "OK"

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username','').strip()
    password = request.form.get('password','')
    valid, msg = validate_input(username, password)
    if not valid:
        return msg, 400
    db = get_db()
    # SECURE: Parameterized query prevents SQL Injection
    row = db.execute("SELECT id, password_hash, role FROM users WHERE username=?", (username,)).fetchone()
    if row and check_password_hash(row[1], password):
        login_user(User(row[0], username, row[2]))
        return "Login successful"
    return "Invalid credentials", 401

@app.route('/search')
@login_required
def search():
    q = request.args.get('q','')[:100]
    safe_q = html.escape(q)  # SECURE: XSS prevention
    return render_template_string(f"<h1>Results for {safe_q}</h1>")

@app.route('/admin/delete', methods=['POST'])
@require_role('admin')  # SECURE: RBAC
def delete():
    return "Deleted"

if __name__ == '__main__':
    app.run(debug=False)