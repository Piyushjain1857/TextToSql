import sqlite3

## Creating a connection to the SQLite database
connection = sqlite3.connect("student.db")

## Creating a cursor object to execute SQL commands
cursor = connection.cursor()

## Creating a table named STUDENT
table_info = """
CREATE TABLE IF NOT EXISTS STUDENT (
    NAME VARCHAR(20),
    CLASS VARCHAR(20),
    ADDRESS VARCHAR(50),
    SECTION VARCHAR(20),
    MARKS INT
)
"""

## Executing the SQL command to create the table
cursor.execute(table_info)

## Inserting some data into the table
cursor.execute("INSERT INTO STUDENT VALUES('John Doe', '10th', '123 Main St', 'A', 85)")
cursor.execute(
    "INSERT INTO STUDENT VALUES('Jane Smith', '10th', '456 Elm St', 'B', 90)"
)
cursor.execute(
    "INSERT INTO STUDENT VALUES('Alice Johnson', '11th', '789 Oak St', 'A', 95)"
)
cursor.execute(
    "INSERT INTO STUDENT VALUES('Bob Brown', '11th', '321 Pine St', 'B', 80)"
)
cursor.execute(
    "INSERT INTO STUDENT VALUES('Charlie Davis', '12th', '654 Maple St', 'A', 88)"
)

## Displaying the data from the table
print("Data in the STUDENT table:")
data = cursor.execute("SELECT * FROM STUDENT")
for row in data:
    print(row)

## Closing the connection
connection.commit()
connection.close()