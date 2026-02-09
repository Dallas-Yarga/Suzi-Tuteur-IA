# Patch pour contourner la vérification de version MySQL
# À importer avant Django

import sys

# Créer un module fake mysqlclient
class FakeMySQLdb:
    __version__ = '2.2.0'
    version_info = (2, 2, 0, 'final', 0)
    
    def __getattr__(self, name):
        import pymysql
        return getattr(pymysql, name)

# Installer pymysql comme MySQLdb
import pymysql
pymysql.install_as_MySQLdb()

# Override le module
sys.modules['MySQLdb'] = FakeMySQLdb()
sys.modules['_mysql'] = FakeMySQLdb()

print("✅ Patch MySQL appliqué avec succès")
