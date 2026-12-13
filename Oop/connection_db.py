import pyodbc

server = 'KK\\MSSQLSERVER01'
database = 'TestDb'
username = 'sa'
password = 'Digital*123'

conn = pyodbc.connect(
    f'DRIVER={{ODBC Driver 17 for SQL Server}};'
    f'SERVER={server};'
    f'DATABASE={database};'
    f'UID={username};'
    f'PWD={password};'
)

cursor = conn.cursor()

cursor.execute("SELECT * from Customer")
for row in cursor.fetchall():
    print(row)

conn.close()