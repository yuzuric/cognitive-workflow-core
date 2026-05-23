"""
Entry point for the agent orchestration runtime.
Runs cooperative agent workflows powered by Xiaomi MiMo.
"""
import asyncio
import logging
from cognitive_workflow_core.orchestrator import Orchestrator
from cognitive_workflow_core.config import load_config

logger = logging.getLogger(__name__)


async def main() -> None:
    config = load_config("config.yaml")
    orch = Orchestrator(
        model=config["model"],
        api_key=config["api_key"],
        max_parallel=config.get("max_parallel", 4),
    )

    workflow = await orch.load_workflow("workflows/research.yaml")
    result = await orch.execute(workflow, inputs={{"topic": "MiMo capabilities"}})

    logger.info("workflow_complete", extra={{"steps": len(result.steps)}})
    for step in result.steps:
        print(f"[{{step.agent}}] {{step.output[:80]}}...")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    asyncio.run(main())
