from agent.agent import ResearchAgent

def test_run_query():
    agent = ResearchAgent()
    result = agent.run_query("What are the ethical implications of AGI?")
    assert "AGI" in result
