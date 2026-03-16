from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "database.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Главная страница (исправляет 404)
@app.route("/")
def home():
    return """
    <h1>University API</h1>
    <p>Доступные маршруты:</p>
    <ul>
        <li>GET /classes - список занятий</li>
        <li>POST /login - авторизация</li>
        <li>POST /attendance - посещаемость</li>
    </ul>
    """


# Получение занятий
@app.route("/classes", methods=["GET"])
def get_classes():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT subject, time, room FROM classes")
    classes = cursor.fetchall()

    result = []

    for c in classes:
        result.append({
            "subject": c["subject"],
            "time": c["time"],
            "room": c["room"]
        })

    conn.close()

    return jsonify(result)


# Авторизация
@app.route("/login", methods=["POST"])
def login():

    data = request.json
    login = data.get("login")
    password = data.get("password")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE login=? AND password=?",
        (login, password)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Аутентификация успешна"})
    else:
        return jsonify({"error": "Неверный логин или пароль"}), 401


# Посещаемость
@app.route("/attendance", methods=["POST"])
def attendance():

    data = request.json
    login = data.get("login")
    password = data.get("password")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT absences FROM students WHERE login=? AND password=?",
        (login, password)
    )

    student = cursor.fetchone()
    conn.close()

    if student:
        return jsonify({
            "login": login,
            "absences": student["absences"]
        })
    else:
        return jsonify({"error": "Ошибка аутентификации"}), 401


if __name__ == "__main__":
    app.run(debug=True)
