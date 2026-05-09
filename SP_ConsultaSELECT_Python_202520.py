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
    #Parámetro de Entrada
    l_IDCurso = int(input("\n\n\tIngrese ID del Curso a Consultar: \t"))
    
    #Crear Cursor
    micursor = conexion.cursor()
    
    # Llamar a SP para Consulta la tabla "Cursos"
    SENTENCIA_SQL = "{CALL sp_ListadoCursos (?)}"
    micursor.execute(SENTENCIA_SQL, (l_IDCurso,))
    
    # Obtener los resultados  
    print("\n\n\t\t\tDatos del Curso:")
    rows = micursor.fetchall()
    
    for row in rows:
        print(row)

    print("\nOk ... Proceso Culminado con Exito: \n")
finally:
    print("Conexion Cerrada: \n")