# Script pour créer la base de données MySQL
import pymysql

try:
    # Connexion au serveur MySQL
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='Dallas12@'
    )
    
    cursor = connection.cursor()
    
    # Créer la base de données
    cursor.execute("CREATE DATABASE IF NOT EXISTS suzi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
    print("✅ Base de données 'suzi_db' créée avec succès!")
    
    cursor.close()
    connection.close()
    
except Exception as e:
    print(f"❌ Erreur: {e}")
