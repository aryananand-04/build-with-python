import datetime as dt

from flask import Flask, render_template
import requests

from post import Post

JSON_URL = "https://api.npoint.io/fce4df05100e25cfbc7f"

app = Flask(__name__)


def get_current_year():
    return dt.datetime.now().year


@app.route("/")
def home():
    return render_template("index.html", posts=post_list, year=get_current_year())


@app.route("/about.html")
def about():
    return render_template("about.html", year=get_current_year())


@app.route("/contact.html")
def contact():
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
