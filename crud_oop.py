import pyodbc
import json

class GestorCursos:
    def __init__(self):
        """incializamos automaticamente ya leyendo el archivo json, al comiezno tuvimos 
        pblemas porque estaba mal el usuario y pusimos el que usamos en esta clase"""
        # Empezamos asumiendo que no hay conexión por si algo falla
        self.conexion = None 
        
        try:
            # Leemos el archivo JSON
            with open('config.json', 'r') as archivo_config:
                config = json.load(archivo_config)
            
            usuario_json = config['sql_server']['user']
            password_json = config['sql_server']['password']
            
            # datos del servidor de la compu
            name_server = r'(localdb)\MSSQLLocalDB'
            database = 'UDEMYTEST1'
            controlador_odbc = 'ODBC Driver 17 for SQL Server'

            # creamos la cadena y conectamos
            self.connection_string = f'DRIVER={controlador_odbc};SERVER={name_server};DATABASE={database};UID={usuario_json};PWD={password_json}'
            self.conexion = pyodbc.connect(self.connection_string)
            print("\n✅ Conexión exitosa a la base de datos UDEMYTEST1.")
            
        except FileNotFoundError:
            print("\n❌ ¡Pilas! No encuentro el archivo 'config.json'. Asegúrate de que esté en la misma carpeta que este script.")
        except Exception as e:
            print("\n❌ Error crítico al conectar a SQL Server:", e)

    def crear_registro(self):
        print("\n\t--- 1. INSERTAR NUEVO CURSO ---")
        try:
            id_curso = int(input("Ingrese el ID del Curso: "))
            nombre = input("Ingrese el Nombre del Curso: ")
            descripcion = input("Ingrese la Descripción: ")
            precio = float(input("Ingrese el Precio x Hora (ej. 15.50): "))
            tipo = input("Ingrese el Tipo de Curso (Virtual/Presencial): ")

            cursor = self.conexion.cursor()
            sql = "INSERT INTO Cursos (IDCurso, NombreCurso, Descripcion, PrecioxHora, TipoCurso) VALUES (?, ?, ?, ?, ?)"
            cursor.execute(sql, (id_curso, nombre, descripcion, precio, tipo))
            self.conexion.commit()
            print(f"\n✅ ¡Curso '{nombre}' guardado exitosamente!")
        except Exception as e:
            print("\n❌ Error al insertar el curso:", e)

    def consultar_registros(self):
        print("\n\t--- 2. CATÁLOGO DE CURSOS ---")
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT IDCurso, NombreCurso, PrecioxHora, TipoCurso FROM Cursos")
            records = cursor.fetchall()
            
            if not records:
                print("No hay cursos registrados actualmente.")
                
            for r in records:
                print(f"ID: {r.IDCurso} | Curso: {r.NombreCurso} | Precio: ${r.PrecioxHora:.2f} | Tipo: {r.TipoCurso}")
        except Exception as e:
            print("\n❌ Error al consultar registros:", e)

    def actualizar_registro(self):
        print("\n\t--- 3. ACTUALIZAR PRECIO DE UN CURSO ---")
        try:
            id_curso = int(input("Ingrese el ID del Curso a modificar: "))
            nuevo_precio = float(input("Ingrese el nuevo Precio x Hora: "))

            cursor = self.conexion.cursor()
            sql = "UPDATE Cursos SET PrecioxHora = ? WHERE IDCurso = ?"
            cursor.execute(sql, (nuevo_precio, id_curso))
            self.conexion.commit()
            print(f"\n✅ ¡Precio actualizado a ${nuevo_precio:.2f} para el Curso ID {id_curso}!")
        except Exception as e:
            print("\n❌ Error al actualizar el curso:", e)

    def eliminar_registro(self):
        print("\n\t--- 4. ELIMINAR CURSO ---")
        try:
            id_curso = int(input("Ingrese el ID del Curso a eliminar: "))

            cursor = self.conexion.cursor()
            sql = "DELETE FROM Cursos WHERE IDCurso = ?"
            cursor.execute(sql, (id_curso,))
            self.conexion.commit()
            print(f"\n✅ ¡El Curso con ID {id_curso} fue eliminado del sistema!")
        except Exception as e:
            print("\n❌ Error al eliminar el curso:", e)

    def ejecutar_menu(self):
        """Mantiene el programa corriendo hasta que el usuario decida salir"""
        while True:
            # Seguro de vida: Si no hay conexión, abortamos el menú
            if self.conexion is None:
                print("\n⚠️ No hay conexión a la base de datos. Arregla el error de arriba y vuelve a intentar.")
                break

            print("\n\t****************************")
            print("\t** SISTEMA CRUD UDEMYTEST **")
            print("\t****************************")
            print("\tOpciones CRUD:\n")
            print("\t1. Crear registro")
            print("\t2. Consultar registros")
            print("\t3. Actualizar registro")
            print("\t4. Eliminar registro")
            print("\t5. Salir\n")

            opcion = input("Seleccione una opción 1-5:\t")

            if opcion == '1':
                self.crear_registro()
            elif opcion == '2':
                self.consultar_registros()
            elif opcion == '3':
                self.actualizar_registro()
            elif opcion == '4':
                self.eliminar_registro()
            elif opcion == '5':
                print("\nSaliendo del programa...")
                self.conexion.close()
                print("✅ Conexión Cerrada.")
                break
            else:
                print("\n❌ Opción no válida. Por favor, seleccione un número del 1 al 5.")

# ==========================================
# PUNTO DE ARRANQUE DEL PROGRAMA
# ==========================================
if __name__ == "__main__":
    app = GestorCursos()
    app.ejecutar_menu()