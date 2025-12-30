from flask import Flask, render_template, request, redirect, session
import mysql.connector
import logging

app = Flask(__name__)
app.secret_key = "clinic_secret"

# ---------------- LOGGING ----------------
logging.basicConfig(
    filename="clinic_app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

# ---------------- DB CONNECTION ----------------
def get_db():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="123456",
        database="clinic_db"
    )

# ---------------- LOGIN ----------------
@app.route("/")
def login_page():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.form.get("password")
    role = request.form.get("role")

    # Doctor login
    if role == "doctor":
        db = get_db()
        cur = db.cursor()
        cur.execute(
            "SELECT id FROM doctors WHERE email=%s AND password=%s",
            (email, password)
        )
        doctor = cur.fetchone()
        db.close()

        if doctor:
            session["doctor_id"] = doctor[0]
            logging.info("Doctor logged in")
            return redirect("/doctor")

    # Receptionist login
    if role == "receptionist":
        if email == "reception@clinic.com" and password == "123":
            session["receptionist"] = True
            logging.info("Receptionist logged in")
            return redirect("/receptionist")

    logging.warning("Invalid login attempt")
    return "Invalid Login"

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ---------------- RECEPTIONIST DASHBOARD ----------------
@app.route("/receptionist")
def receptionist():
    if "receptionist" not in session:
        return redirect("/")
    return render_template("receptionist.html")

# ---------------- ADD PATIENT ----------------
@app.route("/add_patient", methods=["GET", "POST"])
def add_patient():
    if "receptionist" not in session:
        return redirect("/")

    if request.method == "POST":
        db = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO patients (name, age, gender) VALUES (%s,%s,%s)",
            (request.form["name"], request.form["age"], request.form["gender"])
        )
        db.commit()
        db.close()

        logging.info("Patient added")
        return redirect("/patients")

    return render_template("add_patient.html")

# ---------------- VIEW PATIENTS ----------------
@app.route("/patients")
def patients():
    if "receptionist" not in session:
        return redirect("/")

    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM patients")
    patients = cur.fetchall()
    db.close()

    return render_template("patients.html", patients=patients)

# ---------------- GENERATE TOKEN ----------------
@app.route("/generate_token/<int:patient_id>")
def generate_token(patient_id):
    if "receptionist" not in session:
        return redirect("/")

    db = get_db()
    cur = db.cursor()

    cur.execute("SELECT IFNULL(MAX(token_number), 0) FROM tokens")
    token_no = cur.fetchone()[0] + 1

    cur.execute(
        "INSERT INTO tokens (patient_id, token_number) VALUES (%s,%s)",
        (patient_id, token_no)
    )
    db.commit()
    db.close()

    logging.info(f"Token generated for patient {patient_id}")
    return redirect("/patients")

# ---------------- BILLING (FINAL & CORRECT) ----------------
@app.route("/billing/<int:patient_id>", methods=["GET", "POST"])
def billing(patient_id):
    if "receptionist" not in session:
        return redirect("/")

    if request.method == "POST":
        db = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO billing (patient_id, amount) VALUES (%s,%s)",
            (patient_id, request.form["amount"])
        )
        db.commit()
        db.close()

        logging.info(f"Billing generated for patient {patient_id}")
        return redirect("/patients")

    return render_template("billing.html", patient_id=patient_id)

# ---------------- DOCTOR DASHBOARD ----------------
@app.route("/doctor")
def doctor():
    if "doctor_id" not in session:
        return redirect("/")

    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM patients")
    patients = cur.fetchall()
    db.close()

    return render_template("doctor.html", patients=patients)

# ---------------- PRESCRIPTION ----------------
@app.route("/prescription/<int:patient_id>", methods=["GET", "POST"])
def prescription(patient_id):
    if "doctor_id" not in session:
        return redirect("/")

    if request.method == "POST":
        db = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO prescriptions (patient_id, details) VALUES (%s,%s)",
            (patient_id, request.form["details"])
        )
        db.commit()
        db.close()

        logging.info(f"Prescription added for patient {patient_id}")
        return redirect("/doctor")

    return render_template("prescription.html", patient_id=patient_id)

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True, port=5002)

###http://127.0.0.1:5002/