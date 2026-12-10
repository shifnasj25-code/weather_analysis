import psycopg
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
conn=psycopg.connect("postgresql://db1_dgee_user:aat4I2dukEMfk05dJPvRfTreBirXaaNX@dpg-dcd4v7m8bjmc73bb1d2g-a/db1_dgee")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login",methods=["POST","GET"])
def login():
    return render_template("index.html")


@app.route("/signup",methods=["POST","GET"])
def signup():

    if request.method=="POST":
        cur=conn.cursor()
        username=request.form["username"]
        password=request.form["password"]
        cur.execute("""
        INSERT INTO users (username, password)
        VALUES (%s, %s)
        """, ("student1", "password123"))

        conn.commit()

       

        cur.close()
        conn.close()
        return redirect(url_for("login"))
    return render_template("signup.html")

if __name__ == "__main__":
  
    app.run(host="0.0.0.0", debug=False)
