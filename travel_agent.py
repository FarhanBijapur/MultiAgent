import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from tools import get_weather

load_dotenv()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0.3
)


def travel_agent(city, days):

    weather = get_weather(city)

    prompt = f"""
    Plan a structured {days}-day trip to {city}.

    FORMAT STRICTLY using headings:

    ## Cultural & Historical Significance
    (1 paragraph)

    ## Current Weather
    {weather}

    ## Recommended Hotels
    (Bullet points)

    ## Flight Options
    (Common routes travelers use)

    ## Day-wise Itinerary
    Day 1:
    Day 2:
    Continue until Day {days}.

    Keep the response clean and professional.
    """

    response = llm.invoke(prompt)

    return response.content
