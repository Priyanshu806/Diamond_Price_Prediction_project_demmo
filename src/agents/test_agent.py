from src.agents.diamond_agent import ask_diamond_agent

print("====================================")
print("       DIAMOND AI AGENT TEST")
print("====================================")

question = """
Predict the price of this diamond using the ML prediction tool.

Carat: 0.50
Depth: 61.5
Table: 55
X: 5.10
Y: 5.15
Z: 3.15
Cut: Premium
Color: E
Clarity: VS1

Return the predicted price and explain the result.
"""

answer = ask_diamond_agent(question)

print("\nDiamond AI Response:")
print(answer)