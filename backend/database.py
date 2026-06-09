import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="hotel_booking"
)

cursor = db.cursor()