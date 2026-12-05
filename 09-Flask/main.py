from flask import Flask,render_template, url_for, request,jsonify

app = Flask(__name__)

#url => endpoint
@app.route("/")
def hello_world():
    data={
        "message":"welcome to the platform"
    }


    return jsonify(data)

@app.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        name=request.form["username"]
        password=request.form["password"]

        #send it to db and verify 
        friends=["adam","bob","charlie","dam"]
        header="<header>abc header</header>"

        return render_template("welcome.html",name=name,password=password,friends=friends,header=header)
    else:
        return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)