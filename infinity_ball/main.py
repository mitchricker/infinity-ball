from loader import load_responses
from oracle import InfinityBall

responses = load_responses("responses", "mods")

ball = InfinityBall(responses)

while True:
    # No point in saving the user's query to memory...
    input("Ask a question (Enter to shake, Ctrl+C to quit)... ")

    answer = ball.shake()
    print(answer["text"])
