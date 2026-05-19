from flask import Flask, render_template,request
import random
app = Flask(__name__)
@app.route("/", methods=["GET", "POST"])
def home():
     
  winner = " "
  if request.method == "POST":
       names = request.form["names"]
       name_list = names.split(',')
       winner = random.choice(name_list)

  return render_template("toss.html",winner = winner)
    
if __name__ =="__main__" :
    app.run(debug =True)
