from db.query import get_all_quizzes

def register_routes(app):

    @app.route("/")
    def home():
        return "Welcome to Quiz App"



def register_routes(app):
    @app.route("/")
    def home():
        quizzes = get_all_quizzes()

        html = "<h1>Quiz List</h1><ul>"

        for q in quizzes:
            html += f"<li>{q['name']}</li>"

        html += "</ul>"

        return html