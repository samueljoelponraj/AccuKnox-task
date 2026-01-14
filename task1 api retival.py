import requests
import sqlite3
conn = sqlite3.connect("hello1.db")
cur = conn.cursor()
def process(i):
    title = i["docs"][0]["title"]
    aurname = i["docs"][0]["author_name"][0]
    year = i["docs"][0]["first_publish_year"]
    return title, aurname,year
userinput  =int(input("choose option 1: add the book db 2: display"))
if userinput == 1:
    user =input("book name")
    q =user.replace(" ","+")
    api_url = f"https://openlibrary.org/search.json?q={q}"
    response = requests.get(api_url)
    responsejson = response.json()
    
    val = process(responsejson)
    cur.execute('''INSERT INTO BOOK (TITLE, AUTHOR ,YEAR) VALUES (?,?,?)''',val)
    print('values addded succesfully')
    conn.commit()
elif userinput == 2:
    cur.execute(''' SELECT * FROM BOOK''')
    rows = cur.fetchall()
    for row in rows:
        print(row)
else:
    print("invalid")

conn.close()
    

