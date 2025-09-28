import asyncio
import aiohttp
from uagents import Agent, Context, Model
from openai import OpenAI

agent = Agent()
client = OpenAI(api_key="YOUR_API_KEY_HERE")

@agent.on_event("startup")
async def say_hello(ctx: Context):
    """Logs hello message on startup and starts polling"""
    ctx.logger.info(f"Hello, I'm an agent and my address is {ctx.agent.address}.")


def get_itinerary(destination, days):
    prompt = f"""
    Create a meaningful and exciting travel itinerary.
    Destination: {destination}
    Days: {days}
    
    Make it fun, engaging, and easy to read. Add cultural notes,
    hidden gems, and day-by-day recommendations.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # or "gpt-4o" for richer output
        messages=[{"role": "user", "content": prompt}],
    )

    itinerary = response.choices[0].message.content

    # Save to file
    filename = f"{destination.lower().replace(' ', '_')}_itinerary.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(itinerary)

    return itinerary

if __name__ == "__main__":
    agent.run()
