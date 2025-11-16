from implementation import FreeFireSim, Player
import sys
n = 10
if len(sys.argv) > 1:
    try:
        n = int(sys.argv[1])
    except:
        pass
players = [Player(f'Jogador{i}', skill=10 + (i%5)*10) for i in range(1, n+1)]
sim = FreeFireSim(players, seed=42)
winner, rounds, history = sim.run()
print('Winner:', winner, 'Rounds:', rounds)

import random
from collections import deque
from typing import List, Optional

class Player:
    def __init__(self, name: str, skill: int = 50):
        self.name = name
        self.skill = skill  # 0..100
    def __repr__(self):
        return f'Player({self.name}, skill={self.skill})'

class FreeFireSim:
    """
    Battle-royale style simulation using queue + set to track alive players.
    Each 'tick' a random encounter eliminates one player with probability influenced by skill.
    Designed to demonstrate use of queue, set and priority handling.
    """
    def __init__(self, players: List[Player], seed: Optional[int]=None):
        if seed is not None:
            random.seed(seed)
        self.queue = deque(players)  # circle of players for encounters
        self.alive = {p.name: p for p in players}

    def encounter(self):
        # pop two players from the queue to fight; if only one left, they win
        if len(self.alive) <= 1:
            return None, None
        # ensure queue contains only alive players
        while self.queue and self.queue[0].name not in self.alive:
            self.queue.popleft()
        a = self.queue.popleft()
        # find opponent
        opponent = None
        while self.queue:
            if self.queue[0].name in self.alive:
                opponent = self.queue.popleft()
                break
            else:
                self.queue.popleft()
        if opponent is None:
            # put back a and skip
            self.queue.append(a)
            return None, None
        # determine winner biased by skill
        total = a.skill + opponent.skill
        if total == 0:
            prob_a = 0.5
        else:
            prob_a = a.skill / total
        if random.random() < prob_a:
            loser = opponent
            winner = a
        else:
            loser = a
            winner = opponent
        # eliminate loser
        if loser.name in self.alive:
            del self.alive[loser.name]
        # winner returns to queue tail
        if winner.name in self.alive:
            self.queue.append(winner)
        return winner, loser

    def run(self):
        rounds = 0
        history = []
        while len(self.alive) > 1:
            w, l = self.encounter()
            rounds += 1
            if w is None:
                break
            history.append((w.name, l.name))
        winner_name = next(iter(self.alive)) if self.alive else None
        return winner_name, rounds, history

if __name__ == '__main__':
    players = [Player(f'P{i}', skill=10+i*2) for i in range(1,11)]
    sim = FreeFireSim(players, seed=42)
    winner, rounds, history = sim.run()
    print('Winner:', winner, 'Rounds:', rounds)
    for r in history[:10]:
        print('Encounter:', r)