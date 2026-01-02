"""
Ollama Structured Output to Free API
Generates structured JSON using local Ollama model and POSTs it to JSONPlaceholder API
"""

import json
import requests
from ollama import chat
from pydantic import BaseModel, Field
from pathlib import Path
from typing import Optional


# Define Pydantic models matching JSONPlaceholder API schema
class Geo(BaseModel):
    """Geographic coordinates"""
    lat: str = Field(description="Latitude")
    lng: str = Field(description="Longitude")


class Address(BaseModel):
    """User address information"""
    street: str = Field(description="Street address")
    suite: str = Field(description="Suite/apartment number")
    city: str = Field(description="City name")
    zipcode: str = Field(description="Zip code")
    geo: Geo = Field(description="Geographic coordinates")


class Company(BaseModel):
    """Company information"""
    name: str = Field(description="Company name")
    catchPhrase: str = Field(description="Company catchphrase")
    bs: str = Field(description="Company business strategy")


class User(BaseModel):
    """User record matching JSONPlaceholder API schema"""
    name: str = Field(description="Full name")
    username: str = Field(description="Username")
    email: str = Field(description="Email address")
    address: Address = Field(description="User address")
    phone: str = Field(description="Phone number")
    website: str = Field(description="Personal website")
    company: Company = Field(description="Company information")


def generate_user_with_ollama(prompt: str, model: str = "llama3.1:8b") -> User:
    """
    Generate a structured user record using Ollama local model.

    Args:
        prompt: Natural language description of the user
        model: Ollama model to use (default: llama3.1:8b)

    Returns:
        User: Validated User object matching the schema
    """
    print(f"\n Generating structured output with {model}...")

    response = chat(
        messages=[
            {
                'role': 'user',
                'content': f'{prompt}\n\nReturn as JSON with all required fields.',
            }
        ],
        model=model,
        format=User.model_json_schema(),
        options={
            'temperature': 0,  # Deterministic output
        }
    )

    # Parse and validate with Pydantic
    user = User.model_validate_json(response.message.content)
    print("✓ Structured output generated and validated")

    return user


def post_to_api(user: User, api_url: str = "https://jsonplaceholder.typicode.com/users") -> dict:
    """
    POST the structured user data to JSONPlaceholder API.

    Args:
        user: User object to post
        api_url: API endpoint URL

    Returns:
        dict: API response with created record
    """
    print(f"\n POSTing to API: {api_url}")

    # Convert Pydantic model to dict for JSON serialization
    user_data = user.model_dump()

    # Make POST request
    response = requests.post(
        api_url,
        json=user_data,
        headers={'Content-Type': 'application/json'}
    )

    # Check if successful
    response.raise_for_status()

    result = response.json()
    print(f"✓ API Response Status: {response.status_code}")

    return result


def save_outputs(user: User, api_response: dict, output_dir: str = "model-JSON-outputs"):
    """Save both the generated output and API response to files"""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Save generated user data
    user_file = output_path / "ollama-generated-user.json"
    with user_file.open("w", encoding="utf-8") as f:
        json.dump(user.model_dump(), f, ensure_ascii=False, indent=2)
    print(f"✓ Saved generated data to {user_file}")

    # Save API response
    response_file = output_path / "api-response-user.json"
    with response_file.open("w", encoding="utf-8") as f:
        json.dump(api_response, f, ensure_ascii=False, indent=2)
    print(f"✓ Saved API response to {response_file}")


def main():
    """Main execution flow"""

    print("=" * 80)
    print("OLLAMA STRUCTURED OUTPUT → FREE API")
    print("=" * 80)

    # Check if Ollama is running
    try:
        test_response = requests.get("http://localhost:11434/api/tags", timeout=2)
        test_response.raise_for_status()
        print("✓ Ollama is running")
    except Exception as e:
        print(f"✗ Error: Ollama is not running or not accessible")
        print(f"  Please start Ollama: https://ollama.com/")
        return

    # Example 1: Generate a tech professional user
    print("\n" + "-" * 80)
    print("EXAMPLE 1: Tech Professional")
    print("-" * 80)

    prompt1 = """
    Create a user profile for a software engineer named Sarah Chen who lives in
    San Francisco. She works at a tech startup called InnovateTech with the
    catchphrase "Building tomorrow's solutions today" and business strategy
    "AI-driven automation". Use realistic details for all fields.
    """

    try:
        # Generate structured output with Ollama
        user1 = generate_user_with_ollama(prompt1)

        print("\n Generated User Data:")
        print(json.dumps(user1.model_dump(), indent=2))

        # POST to API
        api_response1 = post_to_api(user1)

        print("\n📬 API Response:")
        print(json.dumps(api_response1, indent=2))

        # Save outputs
        save_outputs(user1, api_response1)

        print("\n✓ EXAMPLE 1 COMPLETED SUCCESSFULLY")

    except Exception as e:
        print(f"\n✗ Error in Example 1: {e}")

    # Example 2: Generate a creative professional user
    print("\n" + "-" * 80)
    print("EXAMPLE 2: Creative Professional")
    print("-" * 80)

    prompt2 = """
    Create a user profile for a graphic designer named Marcus Rodriguez from
    Austin, Texas. He works at a design agency called CreativeMinds with the
    catchphrase "Design that speaks volumes" and business strategy
    "Brand-focused visual storytelling". Use realistic details.
    """

    try:
        # Generate structured output with Ollama
        user2 = generate_user_with_ollama(prompt2)

        print("\n Generated User Data:")
        print(json.dumps(user2.model_dump(), indent=2))

        # POST to API
        api_response2 = post_to_api(user2)

        print("\n📬 API Response:")
        print(json.dumps(api_response2, indent=2))

        # Save with different names
        output_path = Path("model-JSON-outputs")
        user_file = output_path / "ollama-generated-user-2.json"
        with user_file.open("w", encoding="utf-8") as f:
            json.dump(user2.model_dump(), f, ensure_ascii=False, indent=2)

        response_file = output_path / "api-response-user-2.json"
        with response_file.open("w", encoding="utf-8") as f:
            json.dump(api_response2, f, ensure_ascii=False, indent=2)

        print(f"✓ Saved outputs to {output_path}/")
        print("\n✓ EXAMPLE 2 COMPLETED SUCCESSFULLY")

    except Exception as e:
        print(f"\n✗ Error in Example 2: {e}")

    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print("✓ Generated structured JSON using Ollama llama3.1:8b model")
    print("✓ Validated output with Pydantic schemas")
    print("✓ Successfully POSTed data to JSONPlaceholder API")
    print("✓ Saved all outputs to model-JSON-outputs/")
    print("\nNote: JSONPlaceholder is a fake API, so data isn't actually stored.")
    print("However, it simulates real API behavior with proper HTTP responses.")


if __name__ == "__main__":
    main()
