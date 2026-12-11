
from pydantic import ValidationError
from main import StudyPlan

# Deliberately invalid data
bad_data = {
    "topic": "Python",
    "difficulty": "expert",
    "estimated_hours": 30,
    "tasks": ["Learn Python"]
}

try:
    result = StudyPlan.model_validate(bad_data)

    print("Unexpected success:", result)

except ValidationError as error:

    print("SUCCESS: Invalid data rejected!")
    print(error)
