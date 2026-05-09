-- =============================================
-- Author:		Geovanni Aucancela
-- Create date: 2025/02/02
-- Description:	SP, Listar Alumnos
-- =============================================
drop procedure sp_ListadoAlumnos
GO
use UDEMYTEST1
go

create procedure sp_ListadoEstudiantes
	@id_empleado int 
AS
BEGIN
	 BEGIN TRY
			 IF EXISTS (SELECT TOP 1 IDEstudiante FROM Estudiantes WHERE IDEstudiante=@id_empleado)
				SELECT EST.NombreEstudiante,EST.ApellidoEstudiante,EST.Email
				FROM Estudiantes EST
				WHERE EST.IDEstudiante=@id_empleado
		    ELSE
				BEGIN
					-- Estudiante no encontrado
					THROW 50001, 'SQL SERVER: ID de Estudiante NO Existe', 1;
				END
				
	 END TRY

    BEGIN CATCH
        -- Manejo de errores
        SELECT 
            ERROR_NUMBER() AS ErrorNumber,
            ERROR_MESSAGE() AS ErrorSQLServer;
            --ERROR_SEVERITY() AS ErrorSeverity,
            --ERROR_STATE() AS ErrorState,
            --ERROR_LINE() AS ErrorLine,
            --ERROR_PROCEDURE() AS ErrorProcedure;
    END CATCH
END
GO

EXECUTE sp_ListadoEstudiantes 1

-- Le damos el permiso explícito para ejecutar el Stored Procedure
GRANT EXECUTE ON dbo.sp_ListadoEstudiantes TO pythonconsultor;
GO



 CREATE PROCEDURE sp_EliminarProducto
 @idproducto INT
 AS
 BEGIN
 BEGIN TRY
 IF NOT EXISTS (SELECT TOP 1 ProductID FROM Products WHERE ProductID = @idproducto)
 BEGIN
 THROW 50001, 'ID Producto no Existe.', 1;
 END
 DELETE FROM Products WHERE ProductID = @idproducto
 END TRY
    BEGIN CATCH
        -- Manejo de errores
        SELECT 
            ERROR_NUMBER() AS ErrorNumber,
            ERROR_MESSAGE() AS ErrorMessage,
            ERROR_SEVERITY() AS ErrorSeverity,
            ERROR_STATE() AS ErrorState,
            ERROR_LINE() AS ErrorLine,
            ERROR_PROCEDURE() AS ErrorProcedure;
        PRINT 'Ocurrió un error al intentar Eliminar el Producto.';
    END CATCH
 END

 ----------------------------------------

 --- PRACTICA DEL MARTES CON PYTHON -----

 ----------------------------------------

 use UDEMYTEST1
go

select * from Estudiantes

use [master]
GO
GRANT CONNECT SQL TO [pythonconsultor]
GO
-- 3. Asignar o Crear Usuario de Base de Datos
USE UDEMYTEST1;
GO
CREATE USER pythonconsultor FOR LOGIN pythonconsultor
GO

USE UDEMYTEST1;
GO

--- LAS PERMISAS ----
-- Le damos el permiso explícito para hacer SELECT en esa tabla
GRANT SELECT ON dbo.Estudiantes TO pythonconsultor;
GO

USE UDEMYTEST1;
GO

-- Le damos la llave para que pueda insertar datos nuevos en la tabla
GRANT INSERT ON dbo.Estudiantes TO pythonconsultor;
GO

-- granteandole el update 
GRANT UPDATE ON dbo.Estudiantes TO pythonconsultor;
GO

-- GRANTEANDO EL DELETE
GRANT DELETE ON dbo.Estudiantes TO pythonconsultor;
GO


select * from Estudiantes