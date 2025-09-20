from typing import Annotated, Sequence, TypedDict
from langgraph.graph import StateGraph, END
from langgraph.types import Command
from langgraph.prebuilt import create_react_agent
from langchain_core.runnables import RunnableConfig
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langgraph.managed.is_last_step import RemainingSteps
import operator
from enum import Enum
from pydantic import BaseModel, Field
from agent_tools import travel_tools, booking_tools
from mains import llm

# ----------------------------------------------------------------------------
#  Implement the multi-agent system
# ----------------------------------------------------------------------------

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    remaining_steps: RemainingSteps


class AgentType(str, Enum):
    """Specify the type of used agents. """
    travel_info_agent = "travel_info_agent"
    accommodation_booking_agent = "accommodation_booking_agent"


class AgentTypeOutput(BaseModel):
    agent: AgentType = Field(..., description="Which agent should handle the query?")


# Structured LLM for routing
llm_router = llm.with_structured_output(AgentTypeOutput)

# -----------------------------------------------------------------------------
# Travel info Agent
# -----------------------------------------------------------------------------

travel_info_agent = create_react_agent(
    model=llm,
    tools=travel_tools,
    state_schema=AgentState,
    name="travel_info_agent",
    prompt="You are a helpful assistant that can search travel Berlin information. "
           " Only use the tools to find the information you need",
)

# -----------------------------------------------------------------------------
# Accommodation Booking Agent
# -----------------------------------------------------------------------------

accommodation_booking_agent = create_react_agent(
    model=llm,
    tools=booking_tools,
    state_schema=AgentState,
    name="accommodation_booking_agent",
    prompt="You are a helpful assistant that can check hotel and BnB room availability and price for a destination in Berlin."
           " You can use the tools to get the information you need. "
           "If the users does not specify the accommodation type, you should check both hotels and BnBs.",
)

# -----------------------------------------------------------------------------
# Router Agent System Prompt Constant
# -----------------------------------------------------------------------------
ROUTER_SYSTEM_PROMPT = (
    "You are a router. Given the following user message, decide if it is a travel information question (about destinations, attractions, or general travel info) "
    "or an accommodation booking question (about hotels, BnBs, room numbers, or prices).\n"
    "If it is a travel information question, respond with 'travel_info_agent'.\n"
    "If it is an accommodation booking question, respond with 'accommodation_booking_agent'."
)


# -----------------------------------------------------------------------------
# Router Agent Node for LangGraph (with structured output)
# -----------------------------------------------------------------------------
def router_agent_node(state: AgentState) -> Command[AgentType]:
    """Router node: decides which agent should handle the user query."""
    messages = state["messages"]
    last_msg = messages[-1] if messages else None
    if isinstance(last_msg, HumanMessage):
        user_input = last_msg.content
        router_messages = [
            SystemMessage(content=ROUTER_SYSTEM_PROMPT),
            HumanMessage(content=user_input)
        ]
        router_response = llm_router.invoke(router_messages)
        agent_name = router_response.agent.value
        return Command(update=state, goto=agent_name)

    return Command(update=state, goto=AgentType.travel_info_agent)


# -----------------------------------------------------------------------------
# Build the LangGraph graph with router, travel_info_agent, and accommodation_booking_agent
# -----------------------------------------------------------------------------
graph = StateGraph(AgentState)
graph.add_node("router_agent", router_agent_node)
graph.add_node("travel_info_agent", travel_info_agent)
graph.add_node("accommodation_booking_agent", accommodation_booking_agent)

graph.add_edge("travel_info_agent", END)
graph.add_edge("accommodation_booking_agent", END)

graph.set_entry_point("router_agent")  # Set the entry point to the router agent
travel_assistant = graph.compile()

# ----------------------------------------------------------------------------
#  Simple CLI interface to test each agent
# ----------------------------------------------------------------------------

def chat_loop(): #A
    print("Berlin Travel Assistant (type 'exit' to quit)")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break
        state = {"messages": [HumanMessage(content=user_input)]}
        config = RunnableConfig(recursion_limit=100)
        result = travel_assistant.invoke(state, config)
        response_msg = result["messages"][-1]
        print(f"Assistant: {response_msg.content}\n")


if __name__ == "__main__":
    chat_loop()