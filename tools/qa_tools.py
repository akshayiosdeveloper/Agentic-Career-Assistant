from memory.db import get_connection


def save_question(question):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO questions (question) VALUES (?)",
        (question,)
    )

    conn.commit()
    conn.close()

    print("✅ save_question called")
    return f"Stored question: {question}"
