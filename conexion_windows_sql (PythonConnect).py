import pyodbc

# Datos de Conexión
name_server = r'(localdb)\MSSQLLocalDB' # <-- servidor exacto
database = 'UDEMYTEST1' # <-- nombre exacto de la DB
username = 'pythonconsultor' # <- aqui escribi diferente al profe xd
password = 'UDLA'
controlador_odbc = 'ODBC Driver 17 for SQL Server'

#Conexion Windows
connection_string = f'DRIVER={controlador_odbc};SERVER={name_server};DATABASE={database};Trusted_Connection=yes;'

# Conexion SQL 
connection_string = f'DRIVER={controlador_odbc};SERVER={name_server};DATABASE={database};UID={username};PWD={password}'

# Establece la conexión
conn = pyodbc.connect(connection_string)

# Creacion de Cursor
cursor_personas = conn.cursor()

# Ejemplo: Consulta la tabla "Person.Person"
cursor_personas.execute('SELECT TOP 20 LastName,FirstName FROM Person.Person')
rows = cursor_personas.fetchall()

for row in rows:
    print(row)

# Cierra la conexión
conn.close()