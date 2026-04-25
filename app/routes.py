from flask import Blueprint, jsonify
from app.system_info import get_system_data

main = Blueprint("main", __name__)   # 👈 ESSA LINHA É ESSENCIAL

@main.route("/")
def home():
    return "Linux API funcionando"

@main.route("/status")
def status():
    return jsonify({"status": "ok"})

@main.route("/system")
def system():
    return jsonify(get_system_data())
