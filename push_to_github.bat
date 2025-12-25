@echo off
echo Configuration de Git et envoi vers GitHub...

:: Vérification si git est accessible
where git >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERREUR] Git n'est pas detecte ! Veuillez installer Git d'abord.
    echo https://git-scm.com/downloads
    
    exit /b
)

:: Commandes Git
git init
git add .
git commit -m "Initial commit of SmartHR with Data Science features"
git branch -M main
git remote add origin https://github.com/oussamataki/SmartHR-.git
git push -u origin main

echo.
echo [SUCCES] Projet envoye vers GitHub !

