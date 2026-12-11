# AI Structured Output Generator

A Python-based project that uses Google's Gemini AI to generate structured JSON data, validate it against a predefined schema, and retry when the generated output is invalid.

## Project Overview

AI models can sometimes generate incomplete or incorrectly formatted data. This project solves that problem by implementing schema validation and a retry mechanism.

The application generates a study plan based on a topic entered by the user. Before returning the result, it validates the generated JSON using Pydantic.

## Features

- **AI-Powered Generation:** Uses Google Gemini API to generate study plans.
- **Structured JSON Output:** Generates JSON according to a predefined schema.
- **Schema Validation:** Uses Pydantic to validate generated data.
- **Invalid Data Rejection:** Rejects data that does not satisfy schema requirements.
- **Retry Mechanism:** Attempts generation up to three times when validation fails.
- **Error Feedback:** Provides validation errors to the model for correction.
- **Typed Data:** Returns validated Python objects instead of unverified JSON.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Google Gemini API | AI-based JSON generation |
| Pydantic | Schema definition and validation |
| JSON | Structured data format |
| python-dotenv | Secure API key management |

## Project Structure

```text
AI-Structured-Output-Generator/
│
├── main.py
├── test_api.py
├── test_validation.py
├── test_retry.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Structured-Output-Generator.git
cd AI-Structured-Output-Generator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the API key

Create a `.env` file in the project directory.

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/api-keys).

**Note:** Never share or upload your API key publicly.

### 4. Run the application

```bash
python main.py
```

Enter a topic when prompted.

Example:

```text
Enter a study topic: Python Programming
```

## Output Schema

The application uses a Pydantic model named `StudyPlan`.

| Field | Data Type | Validation |
|---|---|---|
| topic | String | Minimum 2 characters |
| difficulty | Enum | Beginner, Intermediate, Advanced |
| estimated_hours | Integer | Between 1 and 20 |
| tasks | List of strings | Minimum 3, maximum 5 tasks |

## Example JSON Output

```json
{
    "topic": "Python Programming",
    "difficulty": "beginner",
    "estimated_hours": 10,
    "tasks": [
        "Learn Python variables",
        "Understand data types",
        "Practice conditional statements",
        "Learn loops and functions"
    ]
}
```

## Validation and Retry Mechanism

The application follows these steps:

1. Accepts a topic from the user.
2. Sends a request to Gemini AI.
3. Receives structured JSON output.
4. Validates the output using Pydantic.
5. Rejects invalid data if schema requirements are not satisfied.
6. Retries generation with error feedback, up to three attempts.
7. Returns the validated data if successful.
8. Raises an error if all attempts fail.

The application never returns unvalidated data.

## Testing

The project includes separate test files.

### Test API Connection

```bash
python test_api.py
```

### Test Invalid Data Rejection

```bash
python test_validation.py
```

This test verifies that invalid data is rejected by Pydantic.

### Test Retry Mechanism

```bash
python test_retry.py
```

This test simulates an invalid response followed by a valid response to verify that the retry mechanism works without additional API requests.

## Security

- API keys are stored in a `.env` file.
- The `.env` file must be excluded from Git tracking.
- Never commit secret credentials to GitHub.

## Conclusion

This project demonstrates how structured output generation, schema validation, error handling, and retry mechanisms can improve the reliability of AI-generated data.

It ensures that only validated, typed data is returned to the application.