
# 1. Importar Biblioteca de conexión
import pyodbc

# 2. Declarar variables de Conexión
name_server = r'(localdb)\MSSQLLocalDB' 
database = 'UDEMYTEST1' 
username = 'pythonconsultor' 
password = 'UDLA'
controlador_odbc = 'ODBC Driver 17 for SQL Server'

# 3. Crear Cadena de Conexion.
connection_string = f'DRIVER={controlador_odbc};SERVER={name_server};DATABASE={database};UID={username};PWD={password}'

#4. Establece la conexión
try:
    conexion = pyodbc.connect(connection_string)
except Exception as e:
    print("\n \t Ocurrió un error al conectar a SQL Server: \n\n", e)
else:
    #Crear Cursor
    micursor = conexion.cursor()
    # 1. Ejemplo: Consulta la tabla "Cursos"
    SENTENCIA_SQL = """
        SELECT IDCurso, NombreCurso, Descripcion, PrecioxHora, TipoCurso FROM Cursos
    """ 
    micursor.execute(SENTENCIA_SQL)
    
    print("\n\t\tCONSULTA CURSOS:\n")
    rows = micursor.fetchall()
    for row in rows:
        print(f"{row.IDCurso}\t{row.NombreCurso}\t${row.PrecioxHora:.2f}\t{row.TipoCurso}")
    
    print("\nOk ... Proceso Culminado con Exito: \n")
finally:
    print("Conexion Cerrada: \n")