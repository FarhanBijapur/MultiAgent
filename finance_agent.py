import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from tools import COUNTRY_DATA, get_exchange_rates, get_stock_index

load_dotenv()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0.2
)


def finance_agent(country):

    if country not in COUNTRY_DATA:
        return "Country not supported."

    info = COUNTRY_DATA[country]

    rates = get_exchange_rates(info["currency_code"])
    index_value = get_stock_index(info["ticker"])

    prompt = f"""
    Present the following financial data in a clean, professional format.

    Country: {country}

    Official Currency: {info['currency_name']} ({info['currency_code']})

    Exchange Rates:
    1 {info['currency_code']} equals:
    USD: {rates.get('USD')}
    INR: {rates.get('INR')}
    GBP: {rates.get('GBP')}
    EUR: {rates.get('EUR')}

    Major Stock Exchange: {info['exchange']}
    Index: {info['index_name']}
    Current Index Value: {index_value}

    Also briefly describe what this stock index represents in 1-2 lines.
    """

    response = llm.invoke(prompt)

    return response.content
