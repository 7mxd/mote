---
name: morning-brief
description: A short brief to start the user's day.
---
Steps:
1. Call get_current_time.
2. Wait for the result, then call get_weather. If you do not know the user's city, use the city in the device time zone. 
3. Reply with exactly 3 short lines: a greeting with the day and date, the weather, and one practical tip for that weather. 
4. Below the 3 lines, add the Source line from every tool result. 
Write the 3 lines in the language of the user's latest message.