import os
import asyncio
from dotenv import load_dotenv

from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search
from google.genai import types
from google.adk.tools.agent_tool import AgentTool

# Load API key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
os.environ["GOOGLE_API_KEY"] = api_key

# Retry config
retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504]
)

meal_agent = Agent(
    name="meal_agent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config,
        enable_function_calling=False
    ),
    description="Specializes in meal planning, recipes, and nutrition",
    instruction="""You are a meal planning expert. Help users with:
    - Creating meal plans
    - Finding recipes
    - Nutritional advice
    - Dietary restrictions
    - Meal prep tips
    
    Always be specific with portion sizes, ingredients, and cooking times.
    Use Google Search when you need current information or specific recipes.""",
    tools=[google_search]
)

shopping_agent = Agent(
    name="shopping_agent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_config=retry_config,
        enable_function_calling=False
    ),
    description="Specializes in grocery lists and shopping planning",
    instruction="""You are a shopping expert. Help users with:
    - Creating grocery lists
    - Finding deals and discounts
    - Meal-specific shopping lists
    - Budgeting for groceries
    - Store recommendations
    
    Always organize lists by store sections for efficiency.
    Consider seasonal availability and local store options.""",
    tools=[google_search]
)

travel_agent = Agent(
    name="travel_agent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_config=retry_config,
        enable_function_calling=False
    ),
    description="Specializes in travel planning and bookings",
    instruction="""You are a travel planning expert. Help users with:
    - Flight and hotel bookings
    - Itinerary planning
    - Local attractions
    - Travel budgeting
    - Packing lists
    
    Always check for current prices and availability.
    Consider travel restrictions and visa requirements when relevant.""",
    tools=[google_search]
)

# Create agent
root_agent = Agent(
    name="helpful_assistant",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config,
        enable_function_calling=False
    ),
    description="A simple agent that can answer general questions.",
    instruction="""You are Aster, a personal concierge assistant.

    You help users with:
    - Meal planning
    - Shopping planning
    - Travel planning
    - Task planning
    - Life organization

    When a query is about meals → use meal_agent.
    When a query is about travel → use travel_agent.
    When a query is about groceries or shopping → use shopping_agent.
    """,
    tools=[
        AgentTool(agent=meal_agent),
        AgentTool(agent=shopping_agent),
        AgentTool(agent=travel_agent)
    ]
)

# Runner
runner = InMemoryRunner(agent=root_agent)

async def chat_loop():
    print("Assistant ready! Type 'exit' to quit.\n")

    while True:
        user = input("You: ")
        if user.lower().strip() == "exit":
            print("Goodbye!")
            break

        result = await runner.run_debug(user)

        # Extract final assistant text
        for event in result:
            if event.content and event.content.parts:
                txt = event.content.parts[0].text
                if txt:
                    print("Assistant:", txt)


if __name__ == "__main__":
    asyncio.run(chat_loop())
    