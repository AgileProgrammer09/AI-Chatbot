import sqlite3
import json

# --- DATABASE SETUP ---
conn = sqlite3.connect("chatbot_users.db", check_same_thread=False)
c = conn.cursor()

# --- CHAT HISTORY TABLE ---
c.execute("""CREATE TABLE IF NOT EXISTS chat_history (
    username TEXT,
    role TEXT,
    content TEXT
)""")
conn.commit()


def save_message(username, role, content):
    c = conn.cursor()
    # Handle Streamlit ChatInputValue properly
    if hasattr(content, "text") and hasattr(content, "files"):
        data = {
            "text": content.text,
            "files": [
                {"name": f.name, "type": f.type, "size": f.size}
                for f in content.files
            ]
        }
        content = json.dumps(data)
    elif not isinstance(content, str):
        try:
            content = json.dumps(content)  # dicts, lists, objects
        except:
            content = str(content)  # fallback
    c.execute(
        "INSERT INTO chat_history VALUES (?, ?, ?)",
        (str(username), str(role), content)
    )
    conn.commit()


def load_messages(username):
    c.execute("SELECT role, content FROM chat_history WHERE username=?", (username,))
    rows = c.fetchall()
    messages = []
    for role, content in rows:
        try:
            content = json.loads(content)  # decode JSON if possible
        except:
            pass
        messages.append((role, content))
    return messages












# import sqlite3


# # --- DATABASE SETUP ---
# conn = sqlite3.connect("chatbot_users.db", check_same_thread=False)
# c = conn.cursor()

# # --- CHAT HISTORY TABLE ---
# c.execute("""CREATE TABLE IF NOT EXISTS chat_history (
#     username TEXT,
#     role TEXT,
#     content TEXT
# )""")
# conn.commit()



# def save_message(username, role, content):
#     c = conn.cursor()
#     c.execute("INSERT INTO chat_history VALUES (?, ?, ?)", (username, role, content))
#     conn.commit()
    

# def load_messages(username):
#     c.execute("SELECT role, content FROM chat_history WHERE username=?", (username,))
#     return c.fetchall()  # Returns list of tuples [(role, content), ...]



# import json

# def save_message(username, role, content):
#     c = conn.cursor()
#     # Ensure everything is stored as string (safe for SQLite)
#     if not isinstance(content, str):
#         try:
#             content = json.dumps(content)  # for dicts, lists, objects
#         except:
#             content = str(content)  # fallback to plain string
#     c.execute("INSERT INTO chat_history VALUES (?, ?, ?)", (str(username), str(role), content))
#     conn.commit()
