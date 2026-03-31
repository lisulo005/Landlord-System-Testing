import sys
import os

# This path forces Python to look inside your virtual environment
venv_path = r"C:\Users\user\Downloads\Landlord-Tenant-System-Testing-main\Landlord-Tenant-System-Testing-main\venvenv\Lib\site-packages"
sys.path.insert(0, venv_path)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
from django.core.management import execute_from_command_line
execute_from_command_line(['manage.py', 'runserver', '--noreload'])
