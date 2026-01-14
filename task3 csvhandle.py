import csv
import sqlite3
conn = sqlite3.connect("hello1.db")
cur = conn.cursor()
with open('studentdat.csv', mode ='r') as file:
    csvFile = csv.DictReader(file)
    for i in csvFile:
        value =[i['regno'],i['name'],i['phone'],i['email']]
        cur.execute('''INSERT INTO STUDENT(REGNO,NAME,PHONE,EMAIL) VALUES(?,?,?,?)''',value)
        conn.commit()