
import os
from enum import Enum

from google import genai
from google.genai import types
from pydantic import BaseModel, Field, ValidationError
from dotenv import load_dotenv


# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

client = genai.Client(api_key=api_key.strip())


# 1. Define allowed difficulty levels
class Difficulty(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


# 2. Define JSON schema
class StudyPlan(BaseModel):
    topic: str = Field(min_length=2)

    difficulty: Difficulty

    estimated_hours: int = Field(ge=1, le=20)

    tasks: list[str] = Field(min_length=3, max_length=5)


# 3. Generate and validate study plan
def generate_study_plan(topic):

    error_feedback = ""
    max_retries = 3

    for attempt in range(max_retries):

        try:
            print(f"\nAttempt {attempt + 1} of {max_retries}")

            prompt = (
                f"Create a useful study plan for {topic}. "
                "Provide realistic study tasks."
                f"\n{error_feedback}"
            )

            # Generate structured JSON using Gemini
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=StudyPlan
                )
            )

            if not response.text:
                raise ValueError("Empty response received from Gemini.")

            # 4. Validate JSON using Pydantic
            result = StudyPlan.model_validate_json(
                response.text
            )

            print("Validation successful!")

            return result

        except ValidationError as error:

            print("Validation failed!")

            error_feedback = (
                f"Your previous response had these errors: {error}. "
                "Correct the errors and generate the response again."
            )

        except ValueError as error:

            print("Invalid response:", error)

            error_feedback = (
                f"Previous response was invalid: {error}. "
                "Generate valid JSON again."
            )

        except Exception as error:

            print("API error:", error)
            raise

    raise RuntimeError(
        "Failed to generate valid data after 3 attempts."
    )


# 5. Main program
if __name__ == "__main__":

    topic = input("Enter a study topic: ")

    try:
        result = generate_study_plan(topic)

        print("\nVALIDATED JSON OUTPUT")

        print(result.model_dump_json(indent=4))

    except Exception as error:

        print("\nProgram stopped:", error)
