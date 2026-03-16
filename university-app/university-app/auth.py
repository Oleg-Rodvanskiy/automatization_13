# auth.py
from flask import Blueprint, request, jsonify
import sqlite3

# Создаём Blueprint для аутентификации
auth_bp = Blueprint('auth', __name__)

# Функция получения соединения с БД
def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# Эндпоинт: POST /login
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON data required"}), 400

    login = data.get("login")
    password = data.get("password")

    if not login or not password:
        return jsonify({"error": "Login and password are required"}), 400

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM students WHERE login=? AND password=?", (login, password)
    )
    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Аутентификация успешна"}), 200
    else:
        return jsonify({"error": "Неверный логин или пароль"}), 401

# Эндпоинт: POST /attendance
@auth_bp.route("/attendance", methods=["POST"])
def attendance():
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON data required"}), 400

    login = data.get("login")
    password = data.get("password")

    if not login or not password:
        return jsonify({"error": "Login and password are required"}), 400

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, login, password, absences FROM students WHERE login=? AND password=?",
        (login, password)
    )
    student = cursor.fetchone()
    conn.close()

    if student:
        return jsonify({
            "ID студента": student["id"],
            "Логин": student["login"],
            "Пароль": student["password"],
            "Количество пропусков": student["absences"]
        }), 200
    else:
        return jsonify({"error": "Ошибка аутентификации"}), 401
