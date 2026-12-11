
import json
from types import SimpleNamespace
from unittest.mock import patch

from main import client, generate_study_plan


invalid_response = SimpleNamespace(
    text=json.dumps({
        "topic": "Python",
        "difficulty": "expert",
        "estimated_hours": 30,
        "tasks": ["Learn Python"]
    })
)

valid_response = SimpleNamespace(
    text=json.dumps({
        "topic": "Python",
        "difficulty": "beginner",
        "estimated_hours": 10,
        "tasks": [
            "Learn variables",
            "Practice loops",
            "Understand functions"
        ]
    })
)

with patch.object(
    client.models,
    "generate_content",
    side_effect=[invalid_response, valid_response]
) as mock_api:

    result = generate_study_plan("Python")

    print("\nRETRY TEST RESULT")
    print("API attempts:", mock_api.call_count)
    print("Final result:")
    print(result.model_dump_json(indent=4))
