from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == "admin" and password == "1234":
            return "ورود موفقیت‌آمیز بود!"
        else:
            return "نام کاربری یا رمز عبور اشتباه است!"

    return render_template("index.html")


if __name__ == '__main__':
    app.run(debug=True)
