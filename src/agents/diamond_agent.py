
import os
from pathlib import Path

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition

from src.agents.prompts import DIAMOND_SYSTEM_PROMPT
from src.agents.tools import diamond_tools


# Load .env from the project root
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


def create_diamond_agent():

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY not found. Check your project root .env file."
        )

    # Initialize Gemini
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key
    )

    # Connect ML tools to Gemini
    llm_with_tools = llm.bind_tools(diamond_tools)

    # Assistant node
    def assistant(state: MessagesState):

        messages = [
            SystemMessage(content=DIAMOND_SYSTEM_PROMPT)
        ] + state["messages"]

        response = llm_with_tools.invoke(messages)

        return {"messages": [response]}

    # Build LangGraph workflow
    workflow = StateGraph(MessagesState)

    workflow.add_node("assistant", assistant)
    workflow.add_node("tools", ToolNode(diamond_tools))

    workflow.add_edge(START, "assistant")

    workflow.add_conditional_edges(
        "assistant",
        tools_condition
    )

    workflow.add_edge("tools", "assistant")

    return workflow.compile()


# Create Diamond AI agent
diamond_agent = create_diamond_agent()


# Function to communicate with the agent
def ask_diamond_agent(user_message: str) -> str:

    if not user_message.strip():
        return "Please enter a question."

    result = diamond_agent.invoke({
        "messages": [
            HumanMessage(content=user_message)
        ]
    })

    response = result["messages"][-1].content

    # Return normal text response
    if isinstance(response, str):
        return response

    # Extract text from Gemini's structured response
    if isinstance(response, list):

        text_parts = []

        for item in response:

            if isinstance(item, dict) and item.get("type") == "text":
                text_parts.append(item.get("text", ""))

            elif isinstance(item, str):
                text_parts.append(item)

        return "\n".join(text_parts)

    return str(response)
