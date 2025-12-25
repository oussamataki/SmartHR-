@echo off
cd /d "c:\Users\taki\Downloads\RH"
python manage.py send_reminders >> "logs\reminders.log" 2>&1
echo Done.
