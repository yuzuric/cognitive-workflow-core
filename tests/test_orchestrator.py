"""Tests for orchestrator core."""
import pytest
from cognitive_workflow_core.orchestrator import Orchestrator, StepResult, WorkflowResult


def test_workflow_result_aggregation():
    result = WorkflowResult()
    result.steps.append(StepResult(agent="planner", output="...", tokens_used=120))
    result.steps.append(StepResult(agent="executor", output="...", tokens_used=240))
    result.total_tokens = sum(s.tokens_used for s in result.steps)
    assert result.total_tokens == 360
    assert len(result.steps) == 2


def test_step_result_defaults():
    s = StepResult(agent="agent_a", output="hello")
    assert s.tokens_used == 0
    assert s.duration_ms == 0.0


@pytest.mark.asyncio
async def test_orchestrator_init():
    orch = Orchestrator(model="mimo-7b", api_key="test", max_parallel=2)
    assert orch.client.model == "mimo-7b"
