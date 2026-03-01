import datetime as dt
import smtplib

from flask import Flask, render_template, request
import requests

import config
from post import Post

JSON_URL = "https://api.npoint.io/fce4df05100e25cfbc7f"
SMTP_SERVER = "smtp.mailtrap.io"
SMTP_PORT = "2525"
SUBJECT_TEXT = "A Message from the Blog Capstone Project"
RECEIVER_NAME = "Alert Recipient"
RECEIVER_ADDRESS = "myemail@mydomain.zyx"

app = Flask(__name__)


def get_current_year():
    return dt.datetime.now().year


def send_email(message):
    sender = f"{message['name']} <{message['email']}>"
    receiver = f"{RECEIVER_NAME} <{RECEIVER_ADDRESS}>"
    body = f"Subject: {SUBJECT_TEXT}\nTo: {receiver}\nFrom: {sender}\n\n" \
           f"{message['message']}\n\n" \
           f"From:\nName: {message['name']}\nEmail: {message['email']}\nPhone: {message['phone']}"
    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(config.SMTP_LOGIN, config.SMTP_PASS)
            server.sendmail(sender, receiver, body)
    except smtplib.SMTPServerDisconnected as ex:
        print(ex)
        print("Make sure the SMTP_LOGIN and SMTP_PASS credentials have been set correctly in config.py.")
        return False
    else:
        print(f"A message was sent to {RECEIVER_ADDRESS}.")
        return True


@app.route("/")
def home():
    return render_template("index.html", posts=post_list, year=get_current_year())


@app.route("/about.html")
def about():
    return render_template("about.html", year=get_current_year())


@app.route("/contact.html", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        message = {
            "name": request.form["name"],
            "email": request.form["email"],
            "phone": request.form["phone"],
            "message": request.form["message"]
        }
        if send_email(message):
            status = "Success!"
            text = "Your message has been sent."
        else:
            status = "Something went wrong."
            text = "The message could not be sent."
        return render_template("message.html", status=status, text=text)
    else:
        return render_template("contact.html", year=get_current_year())


@app.route("/post/<int:blog_id>")
def get_post(blog_id):
    found = False
    matched_post = None
    for post in post_list:
        if post.id == blog_id:
            matched_post = post
            found = True
            break
    if found:
        return render_template("post.html", post=matched_post, year=get_current_year())
    else:
        return render_template("index.html", posts=post_list, year=get_current_year())


response = requests.get(JSON_URL)
response.raise_for_status()
raw_data = response.json()
post_list = []
for item in raw_data:
    post_list.append(Post(item["id"], item["author"], item["date"], item["title"],
                          item["subtitle"], item["image_url"], item["body"]))

if __name__ == "__main__":
    app.run(debug=True)
