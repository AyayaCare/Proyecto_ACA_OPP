import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

#Carga el archivo .env para la obtención de datos de usuario y base de datos MySQL
load_dotenv() 

#Esta clase establece la conexión a la base de datos MySQL que fue creada previamente

#Diccionario con datos de la base de datos para la conexión
config = {"host": os.getenv('DB_HOST'), "user": os.getenv('DB_USER'), 
          "password": os.getenv('DB_PASSWORD'), "database": os.getenv('DB_NAME')}

class DataBase:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
              cls._instance = super(DataBase, cls).__new__(cls)
              cls._instance._connect()
        return cls._instance
        
    def _connect(self):    
        try:
            self.mydb = mysql.connector.connect(**config)
            #print("Conectado Correctamente a la Base de Datos")
        except Error as e:
            print(f"Error al conectar la base de datos: {e}")

     #Método para ejecutar querys de la base de datos; el argumento params es None por defecto para que,
     # de esta forma, no esa necesario especificarlo cada vez que no sean necesarios los argumentos       
    def execute_query(self, query, params=None):
        try:
            cursor = self.mydb.cursor(dictionary=True)
            cursor.execute(query, params)
            self.mydb.commit() #Se confirman los cambios en la base de datos
            cursor.close()
            return True #Se retorna True si la consulta se ejecuta correctamente
        except Error as e:
            print(f"Error al ejecutar la consulta {e}")
            return False #Se retorna False si la consulta falla
        
    def fetch(self, query, params=None):
        try:
            cursor = self.mydb.cursor(dictionary=True)
            cursor.execute(query, params)
            result = cursor.fetchall() #Trae todos los resultados de la consulta
            cursor.close()
            return result
        except Error as e:
            print(f"Error al obtener los datos: {e}")
            return None
    
    def close(self):
        if self.mydb:
            self.mydb.close()
