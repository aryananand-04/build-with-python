import datetime as dt

from flask import Flask, render_template
import requests

from post import Post

JSON_URL = "https://api.npoint.io/9b81097a622d688871fa"

app = Flask(__name__)


def get_current_year():
    return dt.datetime.now().year


@app.route("/")
def home():
    return render_template("index.html", posts=post_list, year=get_current_year())


@app.route("/blog/<int:blog_id>")
def get_blog(blog_id):
    found_post = None
    for post in post_list:
        if post.id == blog_id:
            found_post = post
            break
    return render_template("post.html", post=found_post, year=get_current_year())


response = requests.get(JSON_URL)
response.raise_for_status()
raw_data = response.json()
post_list = []
for item in raw_data:
    post_list.append(Post(item["id"], item["title"], item["subtitle"], item["body"]))

if __name__ == "__main__":
    app.run(debug=True)
