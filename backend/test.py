import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("ANTHROPIC_API_KEY")

if not api_key:
    print("ANTHROPIC_API_KEY not found in .env")
    exit(1)

print(f"API Key found: {api_key[:20]}...")


models = [
    "claude-opus-4-7",
    "claude-sonnet-4-6",
    "claude-sonnet-4-20250514",
    "claude-haiku-4-5-20251001",
    "claude-3-5-sonnet-20241022",
]

client = anthropic.Anthropic(api_key=api_key)

print("\n🔍 Testing models...\n")

for model in models:
    try:
        message = client.messages.create(
            model=model,
            max_tokens=50,
            messages=[
                {"role": "user", "content": "Say 'hello' briefly."}
            ]
        )
        print(f"{model}")
        print(f"   Response: {message.content[0].text[:50]}\n")
    except anthropic.NotFoundError:
        print(f"{model} - Not found (not available)\n")
    except anthropic.AuthenticationError:
        print(f"{model} - Authentication failed\n")
    except Exception as e:
        print(f"{model} - Error: {str(e)[:80]}\n")

print("Done! Use a model in your utils.py")
