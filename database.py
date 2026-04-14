import sqlite3


def init_db():
    """Создаём базу данных и таблицу"""
    db = sqlite3.connect("bot.db")
    cursor = db.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            messages INTEGER DEFAULT 0
        )
    """)
    db.commit()
    db.close()
    print("База данных готова!")


def add_user(user_id, username):
    """Добавляем нового юзера"""
    db = sqlite3.connect("bot.db")
    cursor = db.cursor()
    cursor.execute("""
        INSERT OR IGNORE INTO users (user_id, username, messages)
        VALUES (?, ?, 0)
    """, (user_id, username))
    db.commit()
    db.close()


def add_message(user_id):
    """Увеличиваем счётчик сообщений"""
    db = sqlite3.connect("bot.db")
    cursor = db.cursor()
    cursor.execute("""
        UPDATE users SET messages = messages + 1
        WHERE user_id = ?
    """, (user_id,))
    db.commit()
    db.close()


def get_stats():
    """Получаем статистику"""
    db = sqlite3.connect("bot.db")
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]
    cursor.execute("SELECT SUM(messages) FROM users")
    total_messages = cursor.fetchone()[0] or 0
    db.close()
    return total_users, total_messages