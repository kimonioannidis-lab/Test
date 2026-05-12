import pytest
from researcher.models import ResearchTask
from researcher.frameworks import MECEDecomposer
from researcher.agent import ConsultantResearcher

def test_mece_decomposition():
    task = ResearchTask(objective="Analyze market entry for electric bikes in Italy")
    decomposer = MECEDecomposer()
    nodes = decomposer.decompose(task)
    
    assert len(nodes) > 0
    # Updated expectation based on new dynamic logic
    assert any(n.title == "Market Dynamics" for n in nodes)

@pytest.mark.asyncio
async def test_agent_workflow():
    task = ResearchTask(objective="Should we launch a new subscription service?")
    agent = ConsultantResearcher()
    report = await agent.run_task(task)
    
    assert report.objective == task.objective
    assert len(report.key_findings) > 0
    assert len(report.validated_hypotheses) > 0
