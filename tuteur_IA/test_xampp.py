# Test de connexion à MySQL XAMPP
import pymysql

print("🔍 Test de connexion à MySQL XAMPP...")

# Test avec mot de passe vide (défaut XAMPP)
try:
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='',  # Vide par défaut sur XAMPP
        port=3306
    )
    print("✅ Connexion réussie avec mot de passe VIDE (défaut XAMPP)")
    
    # Créer la base si elle n'existe pas
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS suzi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
    print("✅ Base de données 'suzi_db' créée/vérifiée")
    
    cursor.close()
    connection.close()
    
    print("\n📝 Configuration à utiliser dans .env:")
    print("DB_PASSWORD=")
    print("(laisser vide)")
    
except Exception as e1:
    print(f"❌ Échec avec mot de passe vide: {e1}")
    
    # Test avec le mot de passe fourni
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='Dallas12@',
            port=3306
        )
        print("✅ Connexion réussie avec mot de passe Dallas12@")
        
        cursor = connection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS suzi_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print("✅ Base de données 'suzi_db' créée/vérifiée")
        
        cursor.close()
        connection.close()
        
        print("\n📝 Configuration OK dans .env:")
        print("DB_PASSWORD=Dallas12@")
        
    except Exception as e2:
        print(f"❌ Échec avec mot de passe Dallas12@: {e2}")
        print("\n⚠️ Vérifie que XAMPP MySQL est démarré !")
