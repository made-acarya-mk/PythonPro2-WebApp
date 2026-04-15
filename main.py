from db.connection import get_connection
from db.schema import create_tables
from scripts.seed import seed_questions, seed_quiz, seed_quiz_content

def main():
    conn = get_connection()
    print("Database connected:", conn)
    create_tables()
    seed_questions()
    seed_quiz()
    seed_quiz_content()
    print("Database seeded!")
    print("Tables created!")

    conn.close()

if __name__ == "__main__":
    main()