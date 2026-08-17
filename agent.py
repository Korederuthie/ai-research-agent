from dotenv import load_dotenv
from langchain.agents import create_agent

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer

from prompts import RESEARCH_AGENT_PROMPT
from tools import search_web
from models import ResearchReport

load_dotenv()

serializer = JsonPlusSerializer(
    allowed_msgpack_modules=[
        ("models", "ResearchReport")
    ]
)



# Short-term memory for conversation threads
memory = InMemorySaver(
    serde=serializer
                       )


research_agent = create_agent(
    model="openai:gpt-4.1-mini",
    tools=[search_web],
    system_prompt=RESEARCH_AGENT_PROMPT,
    response_format=ResearchReport,
    checkpointer=memory,
)


def run_research_agent(
    question: str,
    thread_id: str
):
    """
    Run the research agent for a specific conversation thread.

    question:
        The user's research question.

    thread_id:
        Unique ID used to maintain conversation memory.
    """

    result = research_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question,
                }
            ]
        },
        {
            "configurable": {
                "thread_id": thread_id,
            }
        },
    )

    return result["structured_response"]