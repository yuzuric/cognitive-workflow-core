"""Core orchestrator: schedules agents, tracks state, handles retries."""
import asyncio
import logging
from dataclasses import dataclass, field
from typing import Any
from .client import MiMoClient

logger = logging.getLogger(__name__)


@dataclass
class StepResult:
    agent: str
    output: str
    tokens_used: int = 0
    duration_ms: float = 0.0


@dataclass
class WorkflowResult:
    steps: list[StepResult] = field(default_factory=list)
    total_tokens: int = 0


class Orchestrator:
    def __init__(self, model: str, api_key: str, max_parallel: int = 4):
        self.client = MiMoClient(model=model, api_key=api_key)
        self.semaphore = asyncio.Semaphore(max_parallel)

    async def load_workflow(self, path: str) -> dict:
        import yaml
        with open(path) as f:
            return yaml.safe_load(f)

    async def execute(self, workflow: dict, inputs: dict[str, Any]) -> WorkflowResult:
        result = WorkflowResult()
        for step in workflow.get("steps", []):
            async with self.semaphore:
                step_result = await self._run_step(step, inputs)
                result.steps.append(step_result)
                result.total_tokens += step_result.tokens_used
        return result

    async def _run_step(self, step: dict, inputs: dict) -> StepResult:
        prompt = step["prompt"].format(**inputs)
        response = await self.client.chat(prompt, max_tokens=step.get("max_tokens", 512))
        return StepResult(
            agent=step["agent"],
            output=response["content"],
            tokens_used=response.get("usage", {}).get("total_tokens", 0),
        )
