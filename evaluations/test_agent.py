import uuid

from agent import run_research_agent
from models import ResearchReport


def test_agent_returns_research_report():
    thread_id = f"test-{uuid.uuid4()}"

    result = run_research_agent(
        "Compare LangGraph and CrewAI for enterprise AI agents.",
        thread_id,
    )

    assert isinstance(result, ResearchReport)


def test_agent_returns_sources():
    thread_id = f"test-{uuid.uuid4()}"

    result = run_research_agent(
        "Compare LangGraph and CrewAI using current information.",
        thread_id,
    )

    assert len(result.sources) > 0


def test_agent_source_scores_are_valid():
    thread_id = f"test-{uuid.uuid4()}"

    result = run_research_agent(
        "Compare LangGraph and CrewAI for production AI agents.",
        thread_id,
    )

    for source in result.sources:
        assert 1 <= source.authority_score <= 5


def test_agent_confidence_is_valid():
    thread_id = f"test-{uuid.uuid4()}"

    result = run_research_agent(
        "Which is more suitable for enterprise use: LangGraph or CrewAI?",
        thread_id,
    )

    assert 0 <= result.confidence_score <= 1


def test_agent_remembers_previous_context():
    thread_id = f"memory-test-{uuid.uuid4()}"

    first_result = run_research_agent(
        (
            "Compare LangGraph and CrewAI for enterprise AI agents. "
            "Recommend one for a financial services organisation."
        ),
        thread_id,
    )

    second_result = run_research_agent(
        (
            "What if ease of development and speed of implementation "
            "become more important than fine-grained control?"
        ),
        thread_id,
    )

    combined_text = (
        second_result.executive_summary
        + " "
        + second_result.recommendation
    ).lower()

    assert (
        "langgraph" in combined_text
        or "crewai" in combined_text
    )


def test_agent_recommendation_is_not_empty():
    thread_id = f"test-{uuid.uuid4()}"

    result = run_research_agent(
        "Compare LangGraph and CrewAI for enterprise AI development.",
        thread_id,
    )

    assert result.recommendation.strip() != ""