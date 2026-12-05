import random
card_letters = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
card_names = dict(zip(range(13), card_letters))
card_nums = dict(zip(card_letters, range(13)))
deck = list(range(13))*4
def deal(players):
    hands = [[] for i in range(players)]
    random.shuffle(deck)
    cur_hand = 0
    for i in range(52):
        hands[cur_hand].append(deck[i])
        cur_hand = (cur_hand + 1)%players
    return hands

def check():
    return True

print("Welcome to the President Engine!")
players = int(input("Input the number of players: "))
hands = [i[:] for i in deal(players)]
for i in range(players):
    hands[i].sort()
turn = 0
loop = True
while loop:
    print(f"It is player {turn+1}'s turn.")
    print(f"Your current hand is: {' '.join([card_names[i] for i in hands[turn]])}")
    move = input("Enter the card to play, or S to skip: ")
    if move == 'S':
        turn = (turn+1)%players
        continue
    else:
        count = int(input("How many of that card to play? "))
        for i in range(count):
            hands[turn].remove(card_nums[move])
        if not hands[turn]:
            print(f"Player {turn+1} won!")
            loop = False
        turn = (turn+1)%players