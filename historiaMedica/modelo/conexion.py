import sqlite3
import os

class ConexionDB:
    def __init__(self):
        ruta_actual = os.path.dirname(os.path.abspath(__file__))  # /modelo
        self.baseDatos = os.path.join(ruta_actual, '..', 'database', 'dbhistorial.db')
        self.baseDatos = os.path.abspath(self.baseDatos)

        print("Ruta final BD:", self.baseDatos)  # debug

        self.conexion = sqlite3.connect(self.baseDatos)
        self.cursor = self.conexion.cursor()

    def cerrarConexion(self):
        self.conexion.commit()
        self.conexion.close()

