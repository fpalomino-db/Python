import mysql.connector

try:
    mybd = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="Tienda"
    )
    print("✅ Conexión exitosa")
except mysql.connector.Error as err:
    print("❌ Error al conectar:", err)
