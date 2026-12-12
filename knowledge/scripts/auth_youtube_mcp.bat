@echo off
echo Running one-time OAuth consent for youtube-studio-mcp (~/.youtube-mcp/token.json)...
echo IMPORTANT: When Google asks which channel/account to sign in as, choose @LearnAIwithHappy (UC7kfCsqqwIcAUk21EXi4j1w).
"%USERPROFILE%\.gemini\mcp-venvs\youtube-studio\Scripts\python.exe" -c "from youtube_mcp.auth import YouTubeAuth; a = YouTubeAuth(); a.authenticate(); yt = a.build_youtube_service(); items = yt.channels().list(part='snippet,statistics', mine=True).execute().get('items', []); print('Connected Channel:', items[0]['id'], items[0]['snippet']['title'], items[0]['snippet'].get('customUrl', '')) if items else print('Authenticated, no channel found')"
pause
