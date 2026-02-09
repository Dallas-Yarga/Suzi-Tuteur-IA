
import pymysql
print(f"Type: {type(pymysql.version_info)}")
print(f"Value: {pymysql.version_info}")
pymysql.version_info = (2, 2, 0, "final", 0)
print(f"Value after set: {pymysql.version_info}")

import sys
pymysql.install_as_MySQLdb()
print(f"MySQLdb version_info: {sys.modules['MySQLdb'].version_info}")
