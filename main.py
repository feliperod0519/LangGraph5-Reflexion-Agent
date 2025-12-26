# This is a sample Python script.

# Press Maj+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
from dotenv import load_dotenv
load_dotenv()

from typing import List
from langchain_core.messages import BaseMessage, ToolMessage
from langgraph.graph import END, MessageGraph

from chains import revisor, first_responder
from tool_executor import execute_tools

MAX_ITERATIONS = 2
builder = MessageGraph()
builder.add_node("draft",first_responder)
builder.add_node("execute_tools",execute_tools)
builder.add_node("revise",revisor)
builder.add_edge("draft","execute_tools")
builder.add_edge("execute_tools","revise")

def event_loop(state: List[BaseMessage])->str:
    count_tool_visits = sum(isinstance(item,ToolMessage) for item in state)
    num_iterations = count_tool_visits
    if num_iterations > MAX_ITERATIONS:
        return END
    return "execute_tools"

builder.add_conditional_edges("revise",event_loop,{END:END,"execute_tools":"execute_tools"})
builder.set_entry_point("draft")
graph = builder.compile()

print(graph.get_graph().draw_ascii())
graph.get_graph().draw_mermaid_png(output_file_path="graph.png")

def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm Hello Reflexion Agent')
    res = graph.invoke("Write about AI-Powered SOC / autonomous soc  problem domain,"
        " list startups that do that and raised capital.")
    print(res[-1].tool_calls[0]["args"]["answer"])

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
