import logging
from dotenv import load_dotenv
from src.llm_client import LLMClient
from src.tools import reverse_text

load_dotenv()

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger("Aster.agent")

class Aster:
    def __init__(self):
        self.llm = LLMClient()

    async def reply(self, message: str) -> str:
        logger.info(f"User said: {message}")

        if not message.strip():
            return "Say something and I'll reply!"
        
        try:
            reply = await self.llm.ask(message)
            logger.info(f"Agent replied: {reply}")
            return reply
        except Exception as e:
            logger.error(f"LLM error: {e}")
            return f"Error from LLM: {str(e)}"
