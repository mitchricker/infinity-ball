import random


class InfinityBall:
    def __init__(self, buckets):
        self.buckets = buckets

    def shake(self):
        roll = random.random()

        if roll < 0.50:
            bucket = "yes"
        elif roll < 0.75:
            bucket = "unclear"
        else:
            bucket = "no"

        return random.choice(self.buckets[bucket])
