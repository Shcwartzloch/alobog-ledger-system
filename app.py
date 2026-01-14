from flask import Flask, render_template_string, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

# Dummy user data
USER = {
    "username": "admin",
    "password": "1234"
}

# ---------- HTML TEMPLATE ----------
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Dashboard</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: 'Inter', sans-serif;
    background: #f1f5f9;
    color: #1e293b;
}

/* Splash */
.splash {
    height: 100vh;
    background: linear-gradient(135deg, #1e3a8a, #2563eb);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 42px;
    font-weight: 700;
}

/* Login */
.login-box {
    width: 380px;
    margin: 120px auto;
    background: white;
    padding: 35px;
    border-radius: 14px;
    box-shadow: 0 20px 40px rgba(0,0,0,0.15);
}

.login-box h2 {
    text-align: center;
    margin-bottom: 25px;
}

.login-box input {
    width: 100%;
    padding: 12px;
    margin-bottom: 15px;
    border-radius: 8px;
    border: 1px solid #cbd5f5;
}

.login-box button {
    width: 100%;
    padding: 12px;
    background: #2563eb;
    border: none;
    border-radius: 8px;
    color: white;
    font-weight: 600;
    cursor: pointer;
    transition: 0.3s;
}

.login-box button:hover {
    background: #1e40af;
}

.error {
    text-align: center;
    color: red;
}

/* Layout */
.sidebar {
    position: fixed;
    top: 0;
    left: 0;
    width: 240px;
    height: 100%;
    background: #0f172a;
    padding: 20px;
    z-index: 1000;
}

.sidebar .logo {
    text-align: center;
    margin-bottom: 30px;
}

.sidebar img {
    width: 80px;
    border-radius: 50%;
}

.sidebar a {
    display: block;
    color: #e5e7eb;
    padding: 14px;
    text-decoration: none;
    border-radius: 8px;
    margin-bottom: 6px;
    transition: 0.3s;
}

.sidebar a:hover {
    background: #1e293b;
}

.main {
    margin-left: 240px;
    padding: 30px;
    min-height: 100vh;
    background: #f1f5f9;
}

.main img {
    max-width: 100%;
    height: auto;
    display: block;
}


/* Header */
.header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 30px;
}

.header h1 {
    margin: 0;
}

/* Cards */
.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 20px;
}

.card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 10px 20px rgba(0,0,0,0.08);
}

.card h3 {
    margin-top: 0;
}
</style>
</head>
<body>


{% if page not in ['splash', 'login'] %}
<div class="sidebar">
    <div class="logo">
        <img src="{{ url_for('static', filename='logo.png') }}">
        <p style="color:white; font-weight:600;">Alobog Store</p>
        <small style="color:#94a3b8;">General Ledger System</small>
    </div>

    <a href="/dashboard">📊 Dashboard</a>
    <a href="/inventory">📦 Inventory</a>
    <a href="/sales">🧾 Sales</a>
    <a href="/utang">📒 Utang List</a>
    <a href="/ledger">📘 General Ledger</a>
    <a href="/reports">📑 Reports</a>
    <a href="#">⚙️ Settings</a>
    <a href="{{ url_for('logout') }}">🚪 Logout</a>
</div>
{% endif %}



{% if page == 'splash' %}
    <div class="splash">
        Welcome to My System
    </div>

    <script>
        setTimeout(function() {
            window.location.href = "/login";
        }, 2500); // 2.5 seconds
    </script>

{% elif page == 'login' %}
    <div class="login-box">
        <h2>Login</h2>
        {% if error %}
            <p class="error">{{ error }}</p>
        {% endif %}
        <form method="POST">
            <input type="text" name="username" placeholder="Username" required>
            <input type="password" name="password" placeholder="Password" required>
            <button type="submit">Login</button>
        </form>
        <p style="text-align:center;">
            <a href="#">Forgot Password?</a>
        </p>
    </div>

{% elif page == 'dashboard' %}

    
    
</div>

<div class="main">
    <div class="header">
        <h1>Dashboard Overview</h1>
        <p>Welcome, {{ user }}</p>
    </div>

    <div class="cards">
        <div class="card">
            <h3>Total Products</h3>
            <p>128 Items</p>
        </div>
        <div class="card">
            <h3>Today's Sales</h3>
            <p>₱ 4,350.00</p>
        </div>
        <div class="card">
            <h3>Outstanding Utang</h3>
            <p>₱ 2,100.00</p>
        </div>
        <div class="card">
            <h3>Net Income</h3>
            <p>₱ 18,420.00</p>
        </div>
    </div>
</div>


{% elif page == 'inventory' %}
<div class="main">
    <h1>📦 Inventory</h1>
    <div class="card">
        <table width="100%">
            <tr>
                <th align="left">Product</th>
                <th align="left">Stock</th>
                <th align="left">Price</th>
            </tr>
            <tr>
                <td>Rice (5kg)</td>
                <td>24</td>
                <td>₱ 260</td>
            </tr>
            <tr>
                <td>Canned Sardines</td>
                <td>58</td>
                <td>₱ 22</td>
            </tr>
            <tr>
                <td>Instant Noodles</td>
                <td>110</td>
                <td>₱ 15</td>
            </tr>
        </table>
    </div>
</div>


{% elif page == 'sales' %}
<div class="main">
    <h1>🧾 Sales Entry</h1>
    <div class="card">
        <p>Sales Form (Demo Only)</p>
        <p>Product: ____________</p>
        <p>Quantity: __________</p>
        <p>Total Amount: ₱ ______</p>
        <p>Date: _____________</p>
    </div>
</div>


{% elif page == 'utang' %}
<div class="main">
    <h1>📒 Utang List</h1>
    <div class="card">
        <table width="100%">
            <tr>
                <th align="left">Customer</th>
                <th align="left">Amount</th>
                <th align="left">Due Date</th>
            </tr>
            <tr>
                <td>Juan Dela Cruz</td>
                <td>₱ 500</td>
                <td>Jan 20, 2026</td>
            </tr>
            <tr>
                <td>Maria Santos</td>
                <td>₱ 1,600</td>
                <td>Jan 25, 2026</td>
            </tr>
        </table>
    </div>
</div>


{% elif page == 'ledger' %}
<div class="main">
    <h1>📘 General Ledger</h1>
    <div class="card">
        <table width="100%">
            <tr>
                <th align="left">Date</th>
                <th align="left">Description</th>
                <th align="left">Debit</th>
                <th align="left">Credit</th>
            </tr>
            <tr>
                <td>Jan 10</td>
                <td>Sales Income</td>
                <td></td>
                <td>₱ 4,350</td>
            </tr>
            <tr>
                <td>Jan 10</td>
                <td>Inventory Purchase</td>
                <td>₱ 1,200</td>
                <td></td>
            </tr>
        </table>
    </div>
</div>


{% elif page == 'reports' %}
<div class="main">
    <h1>📑 Reports</h1>
    <div class="cards">
        <div class="card">
            <h3>Daily Report</h3>
            <p>Total Sales: ₱ 4,350</p>
        </div>
        <div class="card">
            <h3>Monthly Report</h3>
            <p>Total Income: ₱ 18,420</p>
        </div>
    </div>
</div>
{% endif %}




</body>
</html>
"""

# ---------- ROUTES ----------

@app.route("/")
def splash():
    return render_template_string(HTML, page="splash")
    
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        if request.form["username"] == USER["username"] and request.form["password"] == USER["password"]:
            session["user"] = request.form["username"]
            return redirect(url_for("dashboard"))
        else:
            error = "Invalid username or password"
    return render_template_string(HTML, page="login", error=error)

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template_string(HTML, page="dashboard", user=session["user"])

@app.route("/inventory")
def inventory():
    return render_template_string(HTML, page="inventory")

@app.route("/sales")
def sales():
    return render_template_string(HTML, page="sales")

@app.route("/utang")
def utang():
    return render_template_string(HTML, page="utang")

@app.route("/ledger")
def ledger():
    return render_template_string(HTML, page="ledger")

@app.route("/reports")
def reports():
    return render_template_string(HTML, page="reports")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ---------- RUN ----------
if __name__ == "__main__":
    app.run()

