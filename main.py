from db.connection import get_connection

def main():
    conn = get_connection()
    print("Database connected:", conn)
    conn.close()

if __name__ == "__main__":
    main()