from dotenv import load_dotenv
import os
import sys

print(f"Python executable: {sys.executable}")
loaded = load_dotenv()
print(f"dotenv loaded: {loaded}")

key = os.getenv("OPENAI_API_KEY")
print(f"OPENAI_API_KEY present: {bool(key)}")
if key:
    print(f"OPENAI_API_KEY length: {len(key)}")
    print(f"OPENAI_API_KEY prefix: {key[:3]}")
else:
    print("OPENAI_API_KEY is None")

# Also check if other keys are there
print(f"Keys in env (partial): {[k for k in os.environ.keys() if 'API' in k or 'MODEL' in k]}")

print(f"GROQ_API_KEY present: {bool(os.getenv('GROQ_API_KEY'))}")
print(f"MODEL value: {os.getenv('MODEL')}")
