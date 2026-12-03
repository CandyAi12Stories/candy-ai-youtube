import asyncio
import edge_tts
import os

async def create_voice():

    os.makedirs("output", exist_ok=True)

    with open("output/narration.txt", "r", encoding="utf-8") as f:
        text = f.read()

    voice = "te-IN-ShrutiNeural"

    communicate = edge_tts.Communicate(
        text,
        voice
    )

    await communicate.save("output/voice.mp3")

    print("Telugu voice created successfully!")

if __name__ == "__main__":
    asyncio.run(create_voice())
