from memory.model import get_connection


def save_user_data(name, email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        (name, email)
    )

    conn.commit()
    conn.close()

    print("✅ save_user_data called")
    return f"Saved user: {name}, {email}"


def get_user_data(field):
    print(f"---called--- get_user_data for {field}")

    conn = get_connection()
    cursor = conn.cursor()

    query = f"SELECT {field} FROM users ORDER BY id DESC LIMIT 1"
    cursor.execute(query)

    result = cursor.fetchone()
    conn.close()

    if result:
        return f"Your {field} is {result[0]}"

    return f"No {field} found"
