from typing import List

from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

llm = ChatOpenAI(model="gpt-6-luna", use_responses_api=True)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-course!")
    prompt = "Give me 3-5 AI Engineer roles from LinkenIn near me or remotely that offer 150k+"
    result = agent.invoke({"messages": HumanMessage(content=prompt)})
    print(result)


if __name__ == "__main__":
    main()
