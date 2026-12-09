
from src.agents.diamond_agent import ask_diamond_agent

print("=" * 45)
print("        DIAMOND AI AGENT TEST")
print("=" * 45)

question = """
Explain the difference between carat, cut, color and clarity.
"""

try:
    answer = ask_diamond_agent(question)

    print("\nDiamond AI Response:")
    print(answer)

except Exception as error:
    print("\nAgent Error:")
    print(error)
