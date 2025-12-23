from doctest import debug
from operator import truediv

from flask import Flask
from flask_mail import Mail, Message

app = Flask(__name__)


app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'suhanigupta322@gmail.com'
app.config['MAIL_PASSWORD'] = 'qmvu bswz odan gzmt'
app.config['MAIL_USE_TLS']=False
app.config['MAIL_USE_SSL'] = True
mail = Mail(app)

@app.route("/")
def email():
    msg = Message(
        "hello",
        sender = 'suhanigupta322@gmail.com',
        recipients = ["2303051240329@paruluniversity.ac.in"]

    )
    msg.body = "hello take care"
    mail.send(msg)
    return 'email is sent.'
if __name__ == "__main__":
    app.run(debug = True, port=8000)
