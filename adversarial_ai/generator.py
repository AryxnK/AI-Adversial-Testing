import os
import json
import random
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class AdversarialInputGenerator:
    """
    Generates adversarial (invalid, extreme, unexpected)
    inputs for API testing using AI.
    """

    def generate_inputs(self, endpoint_description: str, count: int = 5):
        """
        Generate adversarial inputs using AI.
        Falls back to local generator if API quota/network fails.
        """

        prompt = f"""
        You are a software testing expert.
        Generate exactly {count} adversarial test inputs
        for the following API endpoint.

        Endpoint Description:
        {endpoint_description}

        Rules:
        - Output MUST be valid JSON
        - Return ONLY a JSON array
        """

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                timeout=60
            )

            return response.choices[0].message.content

        except Exception as e:
            # 🔁 FALLBACK MODE
            print("⚠️ OpenAI unavailable, using local adversarial generator")

            fallback_inputs = [
                {"a": 10, "b": 0},
                {"a": "ten", "b": 5},
                {"a": None, "b": 5},
                {"a": 1e100, "b": 1e-100},
                {"a": [], "b": {}}
            ]

            return json.dumps(
                random.sample(fallback_inputs, min(count, len(fallback_inputs)))
            )


if __name__ == "__main__":
    generator = AdversarialInputGenerator()

    endpoint_info = """
    POST /divide
    Input: a (number), b (number)
    """

    result = generator.generate_inputs(endpoint_info)
    print(result)
