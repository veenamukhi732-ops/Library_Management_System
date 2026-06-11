import sqlite3

conn=sqlite3.connect('library.db') 

c=conn.cursor() 

c.execute("PRAGMA foreign_keys=ON")


c.execute("""
            CREATE TABLE IF NOT EXISTS user(
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            role TEXT
           );
""")

c.execute("""
            CREATE TABLE IF NOT EXISTS books(
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_name TEXT,
            author TEXT,
            category TEXT,
            status TEXT
           ); 
""")

c.execute("""
            CREATE TABLE IF NOT EXISTS issue_return(
            issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
            member_id INTEGER,
            book_id INTEGER,
            issue_date TEXT,
            return_date TEXT,
            FOREIGN KEY(book_id) REFERENCES books(book_id) ON DELETE CASCADE
           ); 
""")

def add_user():
  u=input("Enter username: ")
  p=input("Enter password: ")
  r=input("Enter role (librarian/member): ")

  c.execute("INSERT INTO user (username,password,role) VALUES (?,?,?)", (u,p,r))
  conn.commit()
  print("User added successfully!")
#add_user()


def login():
    u=input("Enter username: ")
    p=input("Enter password: ")
    c.execute("SELECT * FROM user WHERE username=? AND password=?", (u,p))
    x=c.fetchone()
    if x:
     print("Login successful!",x[1])    
    else:
        print("Invalid credentials!")
    return x
#logic()

print("======LIBRARY MANAGEMENT SYSTEM======")

role=input("Login as (librarian / member):").lower()

if role=="librarian":
    x=login()
    if x:
        print("\nWelcome Librarian!") 
        while True:
            print("\n1. ADD BOOKS" 
                  "\n2. VIEW BOOKS"
                  "\n3. ISSUE BOOKS"
                  "\n4. RETURN BOOKS"
                  "\n5. EXIT") 
            choice=int(input("Enter your choice: "))
            if choice==1: 
               name=input("Enter book name: ") 
               author=input("Enter author name: ")
               category=input("Enter book category: ") 
               status=input("Status (available/issued): ") 
               c.execute("INSERT INTO books (book_name,author,category,status) VALUES (?,?,?,?)", (name,author,category,status))
               conn.commit()
               print("Book added successfully!") 
            elif choice==2:
              c.execute("SELECT * FROM books")
              books=c.fetchall()
              print("\nBooks in library:")
              for book in books:
                    print(f"ID:{book[0]}, Name:{book[1]}, Author:{book[2]}, Category:{book[3]}, Status:{book[4]}")
            elif choice==3:
                bid=int(input("Enter book ID to issue: "))
                user_id=int(input("Enter member ID: "))
                c.execute("INSERT INTO issue_return (member_id,book_id,issue_date) VALUES (?,?,date('now'))", (user_id,bid))
                c.execute("UPDATE books SET status='issued' WHERE book_id=?", (bid,))
                conn.commit()
                print("Book issued successfully!")
            elif choice==4:
                bid=int(input("Enter book ID to return: "))
                c.execute("UPDATE books SET status='available' WHERE book_id=?", (bid,)) 
                c.execute("UPDATE issue_return SET return_date=date('now') WHERE book_id=? AND return_date IS NULL", (bid,))
                conn.commit()       
                print("Book returned successfully!")
            elif choice==5:
                print("Exiting...")
                break
            else:
                print("Access denied! Invalid choice.")
            
elif role=="member":
    x=login()
    if x:
        print("\nWelcome Member!")
        while True:
            print("\n1. VIEW BOOKS"
                  "\n2. EXIT")
            choice=int(input("Enter your choice: "))
            if choice==1:
                c.execute("SELECT * FROM books")
                books=c.fetchall()
                print("\nBooks in library:")
                for book in books:
                    print(f"ID:{book[0]}, Name:{book[1]}, Author:{book[2]}, Category:{book[3]}, Status:{book[4]}")
            elif choice==2:
                print("Exiting...")
                break
            else:
                print("Invalid choice! Please try again.") 
conn.close()
               
