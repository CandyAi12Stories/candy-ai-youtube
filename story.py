import os
import json
from google import genai

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

prompt = """
Create an original Telugu moral story for children.

Topic: Select an interesting animal story.

Requirements:
- Simple Telugu language.
- 45 seconds narration.
- Divide into 5 scenes.
- Give each scene a visual description.
- Include a meaningful moral.

Return JSON with:
title, scenes, narration, moral.
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print(response.text)
