from graphiti_core import Graphiti
from graphiti_core.driver.falkordb_driver import FalkorDriver
from graphiti_core.nodes import EpisodeType
from datetime import datetime, timezone
import json
from logging import getLogger
logger = getLogger(__name__)

async def initialize_graphiti():
    falkor_driver = FalkorDriver(
        host='localhost',
        port='6379',
        username=None,
        password=None,
    )
    graphiti = Graphiti(graph_driver=falkor_driver)

    await graphiti.build_indices_and_constraints()


async def add_to_kg(graphiti: Graphiti):
    episodes = [
        {
            "content": "Alex Chen joined the AI Research team in May 2022 as a Senior ML Engineer reporting to Maria Gomez.",
            "type": EpisodeType.text,
            "description": "employee spotlight",
            "episode_name": "Employee Spotlight - Alex Chen"
        },
        {
            "content": {
                "name": "Maria Gomez",
                "role": "Head of Product",
                "start_date": "2019-03-01",
                "reports_to": "CTO"
            },
            "type": EpisodeType.json,
            "description": "HR profile export",
            "episode_name": "HR Profile - Maria Gomez"
        },
    ]

    for _, ep in enumerate(episodes):
        logger.info(f"Adding episode to knowledge graph: ", ep["episode_name"])
        await graphiti.add_episode(
            name=ep["episode_name"],
            episode_body=json.dumps(ep["content"]) if isinstance(ep["content"], dict) else ep["content"],
            source=ep["type"],
            source_description=ep["description"],
            reference_time=datetime.now(timezone.utc),
            group_id="internal-graph"
        )