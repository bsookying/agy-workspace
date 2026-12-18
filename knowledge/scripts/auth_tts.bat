@echo off
echo Refreshing Google Cloud Chirp 3: HD TTS OAuth token (~/.gemini/tts_token.json)...
if exist "%USERPROFILE%\.gemini\tts_token.json" del /f /q "%USERPROFILE%\.gemini\tts_token.json"
echo IMPORTANT: Sign in with bensookying@gmail.com (GCP project yt-manager / 25285982070) and click Allow.
"%LOCALAPPDATA%\Python\bin\python.exe" "%USERPROFILE%\knowledge\scripts\tts_cli.py" auth
pause
