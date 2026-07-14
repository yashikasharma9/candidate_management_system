#import sqlite3
import sqlite3

#connect to database
conn=sqlite3.connect('candidate.db')
cursor=conn.cursor()

#Create student table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS candidate(
        id INTEGER PRIMARY KEY,
        student_name TEXT,
        college_name TEXT,
        round1marks REAL,
        round2marks REAL,
        round3marks REAL,
        technical_round_marks REAL,
        total_marks REAL,
        result TEXT,
        rank INTEGER
        )
    """)

conn.commit()

def calculate_result(total):
    if total>=35:
        return "Selected"
    return "Rejected"

def update_rank():
    rows=cursor.execute("""
        SELECT id,total_marks
        FROM candidate
        ORDER BY total_marks DESC
        """).fetchall()

    rank=0
    prev=None

    for i,row in enumerate(rows):
        if row[1] != prev:
                rank=i+1
        cursor.execute("UPDATE candidate SET Rank=? WHERE id=?",(rank,row[0])
        )
        prev=row[1]

    conn.commit()

def add_candidate():
    while True:
        name=input("Student Name:")
        if len(name)<=30:
            break
        print("Student name too long")
    while True:
        college=input("College Name:")
        if len(college)<=50:
            break
        print("College name too long")

    r1=float(input("Enter Round1marks(0-10):"))
    r2=float(input("Enter Round2marks(0-10):"))
    r3=float(input("Enter Round3marks(0-10):"))
    tech=float(input("Enter Technical Round Marks(0-20):"))

    if not(0<=r1<=10 and 0<=r2<=10 and 0<=r3<=10 and 0<=tech<=20):
        print("Invalid Marks")
        return

    total=r1+r2+r3+tech
    result=calculate_result(total)

    cursor.execute("""
    INSERT INTO candidate(student_name,college_name,round1marks,round2marks,round3marks,technical_round_marks,total_marks,result,rank)
    VALUES(?,?,?,?,?,?,?,?,?)
    """,(name,college,r1,r2,r3,tech,total,result,0))

    conn.commit()
    update_rank()
    print("Record Inserted")

def display():
    update_rank()

    rows=cursor.execute("""
        SELECT *
        FROM candidate
        ORDER BY rank
        """).fetchall()

    print("\n")
    print("ID Name College Total Result Rank")

    for r in rows:
        print(r[0],r[1],r[2],r[7],r[8],r[9])

def update():
    id=int(input("Enter ID:"))

    row=cursor.execute("SELECT * FROM candidate WHERE id=?",
        (id,)).fetchone()

    if row is None:
        print("record not found")
        return

    r1=float(input("Round1:"))
    r2=float(input("Round2:"))
    r3=float(input("Round3:"))
    tech=float(input("Technical:"))

    if not (0<=r1<=10 and 0<=r2<=10 and 0<=r3<=10 and 0<=tech<=20):
        print("invalid Marks")
        return

    total=r1+r2+r3+tech
    result=calculate_result(total)

    cursor.execute("""
    UPDATE candidate 
    SET round1marks=?,round2marks=?,round3marks=?,technical_round_marks=?,total_marks=?,result=? WHERE id=?
    """,(r1,r2,r3,tech,total,result,id))

    conn.commit()
    update_rank()
    print("Updated sucessfully")

def delete():
    id=int(input("Enter id:"))
    cursor.execute("DELETE FROM candidate WHERE id=?",(id,))
    conn.commit()
    update_rank()

    print("Deleted successfully")

while True:
    print("\n==== MENU ====")
    print("1.Add Candidate")
    print("2. Display Candidate")
    print("3. Update Candidate")
    print("4. Delete Candidate")
    print("5.Exit")

    ch=input("Enter choice:")

    if ch=="1":
        add_candidate()

    elif ch=="2":
        display()

    elif ch==3:
        update()

    elif ch==4:
        delete()

    elif ch=='5':
        conn.close()
        break

    else:
        print("Invalid choice")

