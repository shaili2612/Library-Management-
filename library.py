# MAIN PROGRAM
import mysql.connector as c

#welcome, db connection, database, & main menu--------------------------------------------------------------------------------

#welcome message
def welcome():  
    print("----------------------------------------")
    print("WELCOME TO THE PEOPLE'S LIBRARY!")
    print("----------------------------------------")
    print(" ")

#connect to MySQL database
def dconnect():  
    global con   
    global cur   
    con = c.connect(host="localhost", user="root", passwd="Mysql@123", database="library") 
    cur = con.cursor()
    
#create table if not exists
def dcreate():   
    cur.execute("CREATE TABLE IF NOT EXISTS bookdata1 (bno CHAR(4) PRIMARY KEY, bname CHAR(20), author CHAR(20), genre CHAR(10), pub CHAR(10), status CHAR(10), qty INT)")
    cur.execute("CREATE TABLE IF NOT EXISTS members1 (mno CHAR(4) PRIMARY KEY, mname CHAR(20), madd CHAR(30), mmob CHAR(10), bno CHAR(4))")
    
#main menu
def menu():
    print("Enter 1 to access BOOK DATA:")
    print("Enter 2 to access MEMBER DATA:")
    print("Enter 3 to ISSUE BOOK:")
    print("Enter 4 to RETURN BOOK:")
    print("Enter 5 to Exit:")
    print(" ")

#sub-menu
def menu1():
    print("Enter 1 to add record:")
    print("Enter 2 to update record:")
    print("Enter 3 to search record:")
    print("Enter 4 to display record:")
    print("Enter 5 to go back to main menu:")
    print(" ")


#Book menu------------------------------------------------------------------------------------------

#add a new book to the library
def addbook():
    bno = input("Enter book code:")
    bname = input("Enter book name:")
    auth = input("Enter author name:")
    gen = input("Enter Genre:")
    pub = input("Enter publication:")
    st = "Available"
    qty = input("Enter Quantity:")
    query = "INSERT INTO bookdata1 VALUES (%s, %s, %s, %s, %s, %s, %s)"
    data = (bno, bname, auth, gen, pub, st, qty)
    cur.execute(query, data)
    con.commit()
    print("Book record added successfully!")

# to display all the books in the library
def displaybook():
    cur.execute('SELECT * FROM bookdata1')
    b = cur.fetchall()
    if not b:
        print("Empty Table")
    else:
        for i in b:
            print(i)

# to search from all the books
def searchbook():
    q = input("Enter Book ID for search:")
    query = "SELECT * FROM bookdata1 WHERE bno = %s"
    data = (q,)
    cur.execute(query, data)
    b = cur.fetchall()
    if not b:
        print("No Record found!")
    else:
        for i in b:
            print(i)
        print("Record found!")
    
# to update existing books
def updatebook():  
    q = input("Enter Book ID for update:")
    data = (q,)
    cur.execute("SELECT * FROM bookdata1 WHERE bno = %s", data) 
    b = cur.fetchall()
    if not b:
        print("No Record found!")
    else:
        new = input("Enter updated name of book:")
        cur.execute("UPDATE bookdata1 SET bname = %s WHERE bno = %s", (new, q))

        new = input("Enter updated Author name:")
        cur.execute("UPDATE bookdata1 SET author = %s WHERE bno = %s", (new, q))

        new = input("Enter updated Publisher name:")
        cur.execute("UPDATE bookdata1 SET pub = %s WHERE bno = %s", (new, q))
        
        new = input("Enter updated Genre:")
        cur.execute("UPDATE bookdata1 SET genre = %s WHERE bno = %s", (new, q))

        new = input("Enter updated STATUS:")
        cur.execute("UPDATE bookdata1 SET status = %s WHERE bno = %s", (new, q))

        new = int(input("Enter updated QTY:"))
        cur.execute("UPDATE bookdata1 SET qty = %s WHERE bno = %s", (new, q))

        con.commit()
        print("UPDATED")


#Member menu-----------------------------------------------------------------------------------------
        
# add member to the library
def addmem():
    mno = input("Enter member ID:")
    mname = input("Enter Member name:")
    memad = input("Enter member's address:")
    mphno = input("Enter Phone number:")
    bno = "NULL"
    query = "INSERT INTO members1 VALUES (%s, %s, %s, %s, %s)"
    data = (mno, mname, memad, mphno, bno)
    cur.execute(query, data)
    con.commit()
    print("Member record added successfully!")

# display all the members
def displaymem():
    cur.execute('SELECT * FROM members1')
    b = cur.fetchall()
    if not b:
        print("Empty Table")
    else:
        for i in b:
            print(i)

# search for members
def searchmember():
    q = input("Enter Member ID for search:")
    data = (q,)
    cur.execute("SELECT * FROM members1 WHERE mno = %s", data)
    k = cur.fetchall()
    if not k:
        print("No record found")
    else:
        for i in k:
            print(i)

# update member's information
def updatemem():
    q = input("Enter Member ID for update:")
    data = (q,)
    cur.execute("SELECT * FROM members1 WHERE mno = %s", data)
    k = cur.fetchall()
    if not k:
        print("No record found")
    else:
        new = input("Enter updated name of Member:")
        cur.execute("UPDATE members1 SET mname = %s WHERE mno = %s", (new, q))

        new = input("Enter updated Address:")
        cur.execute("UPDATE members1 SET madd = %s WHERE mno = %s", (new, q))

        new = input("Enter updated phone number:")
        cur.execute("UPDATE members1 SET mmob = %s WHERE mno = %s", (new, q))

        con.commit()
        print("UPDATED")
        

#issue book
def issuebook():
    q = input("Enter Book ID:")
    data = (q,)
    cur.execute("SELECT * FROM bookdata1 WHERE bno = %s", data)
    b = cur.fetchone()

    if b is None:
        print("Incorrect Book ID")
        return

    if b[6] <= 0:
        print("Book Not Available")
        return

    k = input("Enter Member ID for search:")
    data = (k,)
    cur.execute("SELECT * FROM members1 WHERE mno = %s", data)
    m = cur.fetchone()

    if m is None:
        print("Incorrect Member ID")
        return

    if m[4] != 'NULL':
        print("Please return the old book first.")
        return

    cur.execute("UPDATE members1 SET bno = %s WHERE mno = %s", (q, k))
    cur.execute("UPDATE bookdata1 SET qty = qty - 1 WHERE bno = %s", (q,))
    con.commit()
    
    print("Book issued successfully!")


#return book    
def returnbook():
    k = input("Enter Member ID for return:")
    data = (k,)
    cur.execute("SELECT * FROM members1 WHERE mno = %s", data)
    m = cur.fetchone()

    if m is None:
        print("Incorrect Member ID")
        return

    if m[4] == 'NULL':
        print("No book issued to this member")
        return

    cur.execute("UPDATE bookdata1 SET qty = qty + 1 WHERE bno = %s", (m[4],))
    cur.execute("UPDATE members1 SET bno = 'NULL' WHERE mno = %s", (k,))
    con.commit()
    
    print("Book returned successfully!")


#main program-----------------------------------------------------------------------------------------
welcome()  
dconnect() 
dcreate()  

#main program loop
while True:
    menu() 
    ch1 = int(input("Your choice:"))
    if ch1 == 1:
        while True:
            print("\nBOOK DETAILS")
            menu1()                             
            ch11 = int(input("Your choice:"))
            if ch11 == 1:
                addbook()
            elif ch11 == 2:
                updatebook()
            elif ch11 == 3:
                searchbook()
            elif ch11 == 4:
                displaybook()
            else:
                break
    elif ch1 == 2:
        while True:
            print("\nMEMBER DETAILS")
            menu1()                         
            ch12 = int(input("Your choice:"))
            if ch12 == 1:
                addmem()
            elif ch12 == 2:
                updatemem()
            elif ch12 == 3:
                searchmember()
            elif ch12 == 4:
                displaymem()
            else:
                break
    elif ch1 == 3:
        issuebook()
    elif ch1 == 4:
        returnbook()
    elif ch1 == 5:
        print("Visit us again soon!")
        break




                
                

  
    
