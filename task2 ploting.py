import sqlite3
import matplotlib.pyplot as plt
import requests
#conn = sqlite3.connect("hello1.db")
#cur = conn.cursor()
#cur.execute('''INSERT INTO TESTSCORE(REGNO,TAMIL,ENGLISH,MATHS,SCIENCE,SOCIAL) VALUES (101,80,87,65,78,89),
#(102,81,83,67,71,82),
#(103,89,97,95,75,83),
#(104,89,87,65,72,89),
#(105,87,87,80,75,89),
#(106,70,85,75,98,89)''')
#conn.commit()
url ="http://127.0.0.1:5000/data"
response = requests.get(url)
responsejson = response.json()
regno =[]
avg =[]
for i in responsejson:
    regno.append(i[0])
    s1 =sum(i[1:])/5
    avg.append(s1)
plt.bar(regno, avg)
plt.title('test average score')
plt.xlabel('roll number')
plt.ylabel('average')
plt.show()