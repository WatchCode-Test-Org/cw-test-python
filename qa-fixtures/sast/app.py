"""Deliberately vulnerable. Each flaw is marked with "@sast CWE"; "@safe" marks code that must not be reported."""
import pickle
import random
import sqlite3
import subprocess

import yaml
from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)
db = sqlite3.connect("app.db")


@app.route("/user")
def user():
    cur = db.execute("SELECT * FROM users WHERE id = '%s'" % request.args["id"])  # @sast CWE-89 SQL injection
    return str(cur.fetchall())


@app.route("/ping")
def ping():
    return subprocess.check_output("ping -c 1 " + request.args["host"], shell=True)  # @sast CWE-78 OS command injection


@app.route("/hello")
def hello():
    return render_template_string("<h1>Hello " + request.args.get("name") + "</h1>")  # @sast CWE-1336 Template injection


@app.route("/load", methods=["POST"])
def load():
    pickle.loads(request.data)  # @sast CWE-502 Unsafe deserialization (pickle)
    return str(yaml.load(request.data, Loader=yaml.Loader))  # @sast CWE-502 Unsafe deserialization (YAML)


@app.route("/file")
def read_file():
    return open("/srv/files/" + request.args["file"]).read()  # @sast CWE-22 Path traversal


@app.route("/go")
def go():
    return redirect(request.args["next"])  # @sast CWE-601 Open redirect


@app.route("/safe")
def safe():
    cur = db.execute("SELECT * FROM users WHERE id = ?", (request.args["id"],))  # @safe CWE-89 Parameterized query
    return str(cur.fetchall())


def reset_token():
    return str(random.random())  # @sast CWE-330 Predictable random token


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)  # @sast CWE-489 Debug mode enabled
