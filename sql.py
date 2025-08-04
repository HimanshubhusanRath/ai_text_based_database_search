import sqlite3

# Connection to database
connection = sqlite3.connect("students.db")

# Create cursor object to insert, create table, retrive records
cursor = connection.cursor();

# Table structure
table_ddl = """
        CREATE TABLE STUDENTS(NAME VARCHAR(20), CLASS VARCHAR(10), SECTION VARCHAR(10), MARKS INT);
    """

# DDL and DMLs
cursor.execute(table_ddl)
cursor.execute(''' INSERT INTO STUDENTS VALUES('Alok', 'Economics', 'A', 90) ''')
cursor.execute(''' INSERT INTO STUDENTS VALUES('Ravi', 'Economics', 'B', 80) ''')
cursor.execute(''' INSERT INTO STUDENTS VALUES('Rakesh', 'Geology', 'A', 50) ''')
cursor.execute(''' INSERT INTO STUDENTS VALUES('Rohan', 'History', 'B', 95) ''')

# Retrieve results
print('Lets retrieve results')

data = cursor.execute(''' SELECT * FROM STUDENTS WHERE MARKS > 80''')

for row in data:
    print(row)

# Close connection
connection.commit()
connection.close()