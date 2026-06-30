import mysql.connector as db
con = db.connect(user = "root", password = "swarna2012", host = "localhost", database = "django")
print(con)
con.close()
