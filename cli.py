import sys
from django.core.management import execute_from_command_line

def main():
    # Forward commands to Django's manage.py
    execute_from_command_line(sys.argv)
