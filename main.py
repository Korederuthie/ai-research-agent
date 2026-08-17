from agent import run_research_agent


thread_id = "memory-test-001"


question_1 = """
Compare LangGraph and CrewAI for building enterprise AI agents.

Consider scalability, control, human-in-the-loop capabilities,
learning curve, and production readiness.

Recommend which one would be more suitable for
a financial services organisation.
"""


result_1 = run_research_agent(
    question_1,
    thread_id
)

print("\n================ FIRST RESPONSE ================\n")
print(result_1.recommendation)


question_2 = """
What if the organisation prioritises ease of development
and faster implementation over fine-grained control?

Would your recommendation change?

Make sure you answer specifically in relation to the
two frameworks we were discussing previously.
"""


result_2 = run_research_agent(
    question_2,
    thread_id
)

print("\n================ FOLLOW-UP RESPONSE ================\n")
print("\n================ SOURCES ================\n")

for source in result_2.sources:
    print(f"Title: {source.title}")
    print(f"URL: {source.url}")
    print(f"Type: {source.source_type}")
    print(f"Authority: {source.authority_score}/5")
    print("-" * 50)
    
print(result_2.recommendation)