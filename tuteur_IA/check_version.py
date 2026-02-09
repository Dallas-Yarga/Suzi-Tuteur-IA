
import pymysql
print(f"Original PyMySQL version: {pymysql.version_info}")

pymysql.version_info = (2, 2, 0, "final", 0)
pymysql.install_as_MySQLdb()

import MySQLdb
print(f"Patched MySQLdb version: {MySQLdb.version_info}")

try:
    from django.db.backends.mysql.base import Database
    print(f"Django sees Database version: {Database.version_info}")
except ImportError:
    print("Django import failed (maybe not relevant for direct check)")
except Exception as e:
    print(f"Error checking Django DB: {e}")
