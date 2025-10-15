import psycopg2
from contextlib import contextmanager

db_info = {
    "database": "n70",
    "user": "postgres",
    "password": "123",
    "host": "localhost",
    "port": 5432
}

conn = psycopg2.connect(**db_info)
cursor = conn.cursor()

def commit(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        conn.commit()
        return result
    return wrapper

def permission_required():
    def decorator(func):
        def wrapper(user, *args, **kwargs):
            if user.get("role") == "admin":
                return func(user, *args, **kwargs)
            else:
                print("sizda bu amalni bajarishga ruxsat yoq.")
                return None
        return wrapper
    return decorator

@commit
@permission_required()
def create_post(user, title, content):
    cursor.execute(
        "INSERT INTO posts (title, content) VALUES (%s, %s)", 
        (title, content)
    )
    print("Post yaratildi.")

@commit
@permission_required()
def delete_post(user, post_id):
    cursor.execute("DELETE FROM posts WHERE id = %s", (post_id,))
    print(f"Post ID {post_id} ochirildi.")

admin_user = {"username": "Ali", "role": "admin"}
normal_user = {"username": "Vali", "role": "user"}

create_post(admin_user, "Yangi dars", "Python Decoratorlar haqida")
create_post(normal_user, "Maxfiy post", "Bu korinmasin")

delete_post(admin_user, 1)
delete_post(normal_user, 2)

cursor.close()
conn.close()
