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
    print("\n \t Ocurrió un error al insertar con SQL Server: \n\n", e)
else:
    #Crear Cursor
    micursor = conexion.cursor()
    # Ejemplo: Insertar Tabla Cursos 1 Registro
    SENTENCIA_SQL = """
    INSERT INTO Cursos
    (IDCurso, NombreCurso, Descripcion, PrecioxHora, TipoCurso)
    VALUES(?,?,?,?,?)
    """
    print("\n\t\tINSERTAR NUEVO CURSO:\n")  
    
    ## Ingreso de Informacion
    l_IDCurso = int(input("Ingrese ID del Curso: \t"))
    l_NombreCurso = input("Ingrese Nombre del Curso: \t")
    l_Descripcion = input("Ingrese Descripcion del Curso:\t")
    l_PrecioxHora = float(input("Ingrese Precio x Hora: \t"))
    l_TipoCurso = input("Ingrese Tipo de Curso (Virtual/Presencial):\t")   
         
    micursor.execute(SENTENCIA_SQL, (l_IDCurso, l_NombreCurso, l_Descripcion, l_PrecioxHora, l_TipoCurso))
       
    #Realizar Commit
    micursor.commit()
    print("\nOk ... Insercion Exitosa: \n")        
finally:
    conexion.close()
    print("Conexion Cerrada: \n")
