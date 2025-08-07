from flask import Flask, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    avatar_url = ''
    message = ''
    username_input = ''

    if request.method == 'POST':
        username_input = request.form['username']
        try:
            res = requests.get(f"https://api.roblox.com/users/get-by-username?username={username_input}")
            res.raise_for_status()
            data = res.json()
            if "Id" in data:
                user_id = data["Id"]
                avatar_url = f"https://www.roblox.com/headshot-thumbnail/image?userId={user_id}&width=180&height=180&format=png"
                message = f"✅ Đã tìm thấy người chơi: {username_input}"
            else:
                message = "❌ Không tìm thấy người chơi."
        except:
            message = "⚠️ Lỗi kết nối đến Roblox API."

    return f"""
    <html>
    <head>
        <title>Avatar Roblox Checker</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
    </head>
    <body style='text-align:center; font-family:sans-serif; background:#111; color:#fff; padding:20px;'>
        <h2>🔍 Kiểm tra Avatar Roblox</h2>
        <form method="POST">
            <input type="text" name="username" placeholder="Tên người chơi Roblox" style="padding:10px; font-size:16px;" required>
            <button type="submit" style="padding:10px; font-size:16px;">Tìm</button>
        </form>
        <p>{message}</p>
        {f'<img src="{avatar_url}" style="margin-top:20px; border-radius:10px;" />' if avatar_url else ''}
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run()
