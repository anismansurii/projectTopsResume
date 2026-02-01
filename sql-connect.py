import mysql.connector

try:
    db = mysql.connector.connect(
        host = "localhost" , 
        user = "root" ,
        password = "root" ,
        database = "school"
    )

    cursor = db.cursor()
    print("Database Connected Success")
    print("-----------------------------------")

except mysql.connector.Error as e:
    print("Database Not Connected" , e)


def insertdata():
    try:
        student_name = input("Enter student name ")
        class_name = input("enter class name ")

        sql ="insert into students (sname , class) values(%s , %s )"
        val = (student_name , class_name)

        cursor.execute(sql , val)
        db.commit()
        print("Data Inserted")

    except mysql.connector.Error as e:
        print("data not insrted" , e)

def updatedata():
    try:
        sid = int(input("Enter student id: "))
        sname = input("Enter student name to update: ")
        sclass = int(input("Enter student new class: "))

        sql = "update students set sname=%s , class=%s where id=%s"
        val = (sname , sclass , sid)

        cursor.execute(sql , val)
        db.commit()
        print("Data Updated")

        sql_new = f"select * from students where id={sid}"
        cursor.execute(sql_new)
        data = cursor.fetchone()
        print(data)

    except mysql.connector.Error as e:
        print("data not updated" , e)

def fetchdata():
    try:
        sql = "select * from students"
        cursor.execute(sql)

        data = cursor.fetchall()
        print("students Available")
        for i in data:
            print(i[0] , i[1] , i[2])
    except mysql.connector.Error as err:
        print(err)


def deletedata():
    try:
        sid = int(input("Enter student id: "))
        sql = "delete from students where id=%s"

        val = (sid ,)

        cursor.execute(sql , val)
        db.commit()
        print("Data Deleted")

    except mysql.connector.Error as e:
        print("data not deleted" , e)

while True:
    print("Choose the option")
    print("1. Insert Data")
    print("2. Update Data")
    print("3. Fetch Data")
    print("4. Delete Data")
    print("5. Exit")
    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            insertdata()
        case 2:
            updatedata()
        case 3:
            fetchdata()
        case 4:
            deletedata()
        case 5:
            break
        case _:
            print("Invalid choice")
