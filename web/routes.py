def register_routes(app):

    @app.route("/")
    def home():
        return "Welcome to Quiz App"