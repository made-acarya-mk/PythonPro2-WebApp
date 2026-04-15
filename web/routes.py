from db.query import get_all_quizzes
from flask import redirect, url_for, session, request
from db.query import get_next_question
from flask import render_template

def register_routes(app):

    @app.route("/")
    def home():
        quizzes = get_all_quizzes()
        return render_template("index.html", quizzes=quizzes)
        
    @app.route("/start/<int:quiz_id>")
    def start_quiz(quiz_id):
        session["quiz_id"] = quiz_id
        session["last_id"] = 0
        session["score"] = 0

        return redirect(url_for("question"))

    @app.route("/question", methods=["GET", "POST"])
    def question():
        quiz_id = session.get("quiz_id")
        last_id = session.get("last_id", 0)

        if request.method == "POST":
            user_answer = request.form.get("answer")
            correct_answer = session.get("correct_answer")

            if user_answer == correct_answer:
                session["score"] += 1
                session["feedback"] = "Correct!"
            else:
                session["feedback"] = "Wrong!"

            return redirect(url_for("question"))

        q = get_next_question(last_id, quiz_id)

        if not q:
            return redirect(url_for("result"))

        session["last_id"] = q["id"]
        session["correct_answer"] = q["answer"]

        feedback = session.pop("feedback", None)

        return render_template("question.html", question=q, feedback=feedback)

    @app.route("/result")
    def result():
        score = session.get("score", 0)
        return render_template("result.html", score=score)