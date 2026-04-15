from db.query import get_all_quizzes
from flask import redirect, url_for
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
        return redirect(url_for("question", quiz_id=quiz_id))

    @app.route("/question/<int:quiz_id>")
    def question(quiz_id):
        q = get_next_question(0, quiz_id)

        if not q:
            return "No questions available"

        html = f"""
        <h2>{q['question']}</h2>
        <ul>
            <li>{q['answer']}</li>
            <li>{q['wrong1']}</li>
            <li>{q['wrong2']}</li>
            <li>{q['wrong3']}</li>
        </ul>
        """

        return html