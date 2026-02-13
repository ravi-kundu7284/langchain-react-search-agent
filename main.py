from typing import List

from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch



# from tavily import TavilyClient
# # from langchain_core.prompts import ChatPromptTemplate  
# tavily = TavilyClient()

# @tool
# def search(query: str) -> str:
#     """tool that Search over internet
#     Aegs:
#         query: The search query string.
#     Returns:
#         The search results as a string based on
#         the provided query."""
#     # return f"Search results for '{query}'"
#     return tavily.search(query=query)

# llm = ChatOpenAI()
# tools = [search]
# agent = create_agent(model=llm, tools=tools)

class Source(BaseModel):
    """Schema for a source used by the agent"""

    url: str = Field(description="The URL of the source")


class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""

    answer: str = Field(description="Thr agent's answer to the query")
    sources: List[Source] = Field(
        default_factory=list, description="List of sources used to generate the answer"
    )


llm = ChatOpenAI()
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools, response_format=AgentResponse)
def main():
    print("Hello from langchain-react-search-agent!")
    result = agent.invoke({"messages":HumanMessage(content="What is the capital of France?")})
    print(result)
    # print(result.AIMessage.content)



if __name__ == "__main__":
    main()
