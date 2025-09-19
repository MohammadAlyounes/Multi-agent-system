from typing import Annotated, Sequence, TypedDict
from langgraph.prebuilt import create_react_agent
from langchain_core.runnables import RunnableConfig
from langchain_core.messages import BaseMessage, HumanMessage
import operator
from langgraph.managed.is_last_step import RemainingSteps
from agent_tools import travel_tools, booking_tools
from mains import llm

# ----------------------------------------------------------------------------
#  Implement the multi-agent system
# ----------------------------------------------------------------------------

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    remaining_steps: RemainingSteps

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
        # result = accommodation_booking_agent.invoke(state, config)  # Check the booking agent functionality
        result = travel_info_agent.invoke(state, config)  # Check the travel agent functionality
        response_msg = result["messages"][-1]
        print(f"Assistant: {response_msg.content}\n")


if __name__ == "__main__":
    chat_loop()
