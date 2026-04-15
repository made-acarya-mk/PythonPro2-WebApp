from db.query import get_all_quizzes
from flask import redirect, url_for, session, request
from db.query import get_next_question

def register_routes(app):

    @app.route("/")
    def home():
        quizzes = get_all_quizzes()

        html = "<h1>Quiz List</h1><ul>"

        for q in quizzes:
            html += f"<li><a href='/start/{q['id']}'>{q['name']}</a></li>"

        html += "</ul>"

        return html
    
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
        

        if not quiz_id:
            return "No quiz selected"

        # HANDLE POST (user submit jawaban)
        if request.method == "POST":
            user_answer = request.form.get("answer")
            correct_answer = session.get("correct_answer")

            if user_answer == correct_answer:
                session["score"] += 1
                session["feedback"] = "Correct!"
            else:
                session["feedback"] = "Wrong!"

            return redirect(url_for("question"))

        # HANDLE GET (tampilkan soal)
        q = get_next_question(last_id, quiz_id)
        feedback = session.pop("feedback", None)

        if not q:
            return redirect(url_for("result"))

        # simpan jawaban benar di session
        session["last_id"] = q["id"]
        session["correct_answer"] = q["answer"]

        html = ""

        if feedback:
            html += f"<p><b>{feedback}</b></p>"

        html += f"""
        <h2>{q['question']}</h2>

        <form method="POST">
            <input type="radio" name="answer" value="{q['answer']}"> {q['answer']}<br>
            <input type="radio" name="answer" value="{q['wrong1']}"> {q['wrong1']}<br>
            <input type="radio" name="answer" value="{q['wrong2']}"> {q['wrong2']}<br>
            <input type="radio" name="answer" value="{q['wrong3']}"> {q['wrong3']}<br>

            <button type="submit">Submit</button>
        </form>
        """

        return html

    @app.route("/result")
    def result():
        score = session.get("score", 0)

        return f"<h1>Quiz selesai!</h1><p>Score kamu: {score}</p>"