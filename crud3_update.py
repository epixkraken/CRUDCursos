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

#4. Establece la conexión y realiza Operacion CRUD
try:
    conexion = pyodbc.connect(connection_string)    
except Exception as e:
    print("\n \t Ocurrió un error al Actualizar con SQL Server: \n\n", e)
else:
    #Crear Cursor
    micursor = conexion.cursor()
    
    SENTENCIA_SQL = """UPDATE Cursos
    SET PrecioxHora = ?
    WHERE IDCurso = ?"""
    
    ## Ingreso de Informacion
    print("\n\t Actualizar Informacion Curso:\n")
    l_IDCurso = int(input("Ingrese ID del Curso a modificar: \t"))
    l_Precio = float(input("Ingrese Nuevo Precio x Hora: \t"))
    
    micursor.execute(SENTENCIA_SQL, (l_Precio, l_IDCurso))
    micursor.commit()
    print("\nOk ... Actualización Exitosa: \n")   
finally:
    conexion.close()
    print("Conexion Cerrada: \n")