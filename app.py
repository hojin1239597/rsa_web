from flask import Flask, request, render_template
from rsa import generate_rsa_key, rsa_encrypt_web, rsa_decrypt_web
import os

app = Flask(__name__)

e, d, n = generate_rsa_key()

# 🔑 암호화 타입 저장용 (학습용)
last_is_number = False

@app.route("/", methods=["GET", "POST"])
def index():
    global last_is_number

    result = ""
    message = ""

    if request.method == "POST":
        message = request.form["message"]
        action = request.form["action"]

        if action == "encrypt":
            result, last_is_number = rsa_encrypt_web(message, e, n)

        else:  # decrypt
            cipher = eval(message)  # ⚠️ 학습용
            result = rsa_decrypt_web(cipher, last_is_number, d, n)

    return render_template(
        "index.html",
        message=message,
        result=result
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

