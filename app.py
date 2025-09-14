from flask import Flask, render_template, request
import random

app = Flask(__name__)

choices = ["Rock", "Paper", "Scissors"]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        user_choice = request.form["choice"]
        computer_choice = random.choice(choices)

        if user_choice == computer_choice:
            result = "It's a Tie! 🤝"
        elif (user_choice == "Rock" and computer_choice == "Scissors") or \
                (user_choice == "Paper" and computer_choice == "Rock") or \
                (user_choice == "Scissors" and computer_choice == "Paper"):
            result = "You Win! 🎉"
        else:
            result = "Computer Wins! 💻"

        return render_template("result.html", user=user_choice, computer=computer_choice, result=result)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
