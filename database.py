import sqlite3

DATABASE = "database.db"


def get_db():

    conn = sqlite3.connect(DATABASE)

    conn.row_factory = sqlite3.Row

    return conn


def init_db():

    conn = get_db()

    cur = conn.cursor()

    # ==========================
    # USERS
    # ==========================
    cur.execute("""

    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT UNIQUE NOT NULL,

        email TEXT UNIQUE NOT NULL,

        password TEXT NOT NULL,

        verified INTEGER DEFAULT 0

    )

    """)

    # ==========================
    # VIDEOS
    # ==========================
    cur.execute("""

    CREATE TABLE IF NOT EXISTS videos(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        title TEXT NOT NULL,

        filename TEXT NOT NULL,

        uploader INTEGER NOT NULL,

        upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY (uploader)
            REFERENCES users(id)

    )

    """)

    # ==========================
    # COMMENTS
    # ==========================
    cur.execute("""

    CREATE TABLE IF NOT EXISTS comments(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        video_id INTEGER NOT NULL,

        user_id INTEGER NOT NULL,

        comment TEXT NOT NULL,

        comment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY (video_id)
            REFERENCES videos(id),

        FOREIGN KEY (user_id)
            REFERENCES users(id)

    )

    """)

    conn.commit()

    conn.close()