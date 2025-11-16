
from implementation import FreeFireSim, Player
if __name__ == '__main__':
    players = [Player(f'Jog{i}', skill=10+i) for i in range(1,8)]
    sim = FreeFireSim(players, seed=123)
    winner, rounds, history = sim.run()
    print('Winner:', winner, 'Rounds:', rounds)
    print('History sample:', history[:5])
