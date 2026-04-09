from flask import Flask, request, jsonify
from instagrapi import Client
import os

app = Flask(__name__)
cl = Client()

# ضع بيانات حسابك هنا (يفضل حساب ثانوي للتجربة)
IG_USERNAME = "ضع_اسم_المستخدم_هنا"
IG_PASSWORD = "ضع_كلمة_السر_هنا"

@app.route('/send_dm', methods=['POST'])
def send_dm():
    data = request.json
    target_username = data.get('username')
    message_text = data.get('message')
    
    try:
        # تسجيل الدخول (سيحدث في كل مرة للإيجاز، لكن يفضل تطويره لاحقاً)
        cl.login(IG_USERNAME, IG_PASSWORD)
        user_id = cl.user_id_from_username(target_username)
        cl.direct_send(message_text, [int(user_id)])
        return jsonify({"status": "success", "to": target_username}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
