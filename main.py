from db.connection import get_connection
from db.schema import create_tables
from scripts.seed import seed_questions, seed_quiz, seed_quiz_content
from db.query import get_questions_by_quiz_and_type

def main():
    # conn = get_connection()
    # print("Database connected:", conn)
    # create_tables()
    # seed_questions()
    # seed_quiz()
    # seed_quiz_content()
    # print("Database seeded!")
    # print("Tables created!")
    questions = get_questions_by_quiz_and_type(1, "easy")

    for q in questions:
        print(dict(q))

    # conn.close()

if __name__ == "__main__":
    main()