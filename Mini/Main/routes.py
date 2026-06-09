from flask import Blueprint , render_template , redirect , url_for

main_bp = Blueprint("main_bp", __name__)

@main_bp.route("/")
def home():
    return render_template("home.html")  

@main_bp.route("/mycv")
def mycv():
    return render_template("mycv.html") 

@main_bp.route("/contactme")
def contactme():
    return render_template("contact_me.html") 





