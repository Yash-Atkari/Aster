from src.agent import Aster
import logging
import os
from dotenv import load_dotenv
import asyncio

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "Agent")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("runner")

async def main():
    agent = Aster()

    print("Agent ready! Type something or 'exit' to quit:\n")

    while True:
        user = input("You: ")
        if user.lower() == "exit":
            break

        reply = await agent.reply(user)
        print(f"{APP_NAME}: ", reply)

if __name__ == "__main__":
    asyncio.run(main())
