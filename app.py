import psycopg
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
conn=psycopg.connect("postgresql://db1_dgee_user:aat4I2dukEMfk05dJPvRfTreBirXaaNX@dpg-dcd4v7m8bjmc73bb1d2g-a/db1_dgee")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login",methods=["POST","GET"])
def login():
    if request.method=="POST":
        a=request.form["username"]
        b=request.form["password"]
        conn = psycopg.connect("postgresql://db1_dgee_user:aat4I2dukEMfk05dJPvRfTreBirXaaNX@dpg-dcd4v7m8bjmc73bb1d2g-a.oregon-postgres.render.com/db1_dgee",sslmode="require")

        cur = conn.cursor()

        cur.execute("SELECT * FROM users where username=%s and password=%s",(a,b))

        rows = cur.fetchone()

        if rows:
            return render_template("dashboard.html")
        else:
            return redirect(url_for('home'))

        cur.close()
        conn.close()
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
        """, (username, password))

        conn.commit()

       

        cur.close()
        conn.close()
        return redirect(url_for("login"))
    return render_template("signup.html")

if __name__ == "__main__":
  
    app.run(host="0.0.0.0", debug=False)
