import os
from google import genai

os.makedirs("output", exist_ok=True)

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

prompt = """
Write an original Telugu moral story for children.

Topic: A clever rabbit and a lion.

Requirements:
- Simple Telugu.
- 45 seconds narration.
- Interesting beginning.
- Five scene descriptions.
- A meaningful moral.

Return the story narration only.
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

story = response.text

with open("output/narration.txt", "w", encoding="utf-8") as f:
    f.write(story)

print("Telugu story saved successfully!")
