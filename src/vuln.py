import sqlite3
def get_user(uid):
    db = sqlite3.connect("app.db")
    return db.execute("SELECT * FROM users WHERE id = '%s'" % uid).fetchall()  # SQL injection volontaire
def run(expr):
    return eval(expr)  # eval sur entrée
