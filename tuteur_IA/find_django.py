
import django
import os
with open('django_path.txt', 'w') as f:
    f.write(os.path.dirname(django.__file__))
print("Django path written to django_path.txt")
