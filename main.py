import random
card_letters = ['3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A', '2']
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

def check(card, count): #updated check
    global turn, prev_hand
    if hands[turn].count(card) < count:
        return False
    if prev_hand[0] is not None:
        if prev_hand[1] != count:
            if card == 12 and count == max(1, prev_hand[1]-1):
                return True
            return False
        if prev_hand[0] > card:
            return False
    return True

def get_move(): #continue asking if invalid
    global turn, loop
    while True:
        move = input("Enter the card to play, or S to skip: ")
        if move == 'S':
            return 'S', None
        else:
            count = int(input("How many of that card to play? "))
            if not check(card_nums[move], count):
                print("Invalid move!")
                continue
        return move, count

print("Welcome to the President Engine!")
players = int(input("Input the number of players: "))
hands = [i[:] for i in deal(players)]
for i in range(players):
    hands[i].sort()
turn = 0
loop = True
#variables for last played hand
prev_hand = [None, None]
last_played = None
while loop:
    print(f"It is player {turn+1}'s turn.")
    print(f"Your current hand is: {' '.join([card_names[i] for i in hands[turn]])}")
    #check for everyone skipping
    if last_played == turn:
        print("Everyone skipped! Play anything!")
        prev_hand = [None, None]
    move, count = get_move()
    if move == 'S':
        turn = (turn + 1) % players
        continue
    last_played = turn
    for i in range(count):
        hands[turn].remove(card_nums[move])
    #updated display
    print(f"Player {turn+1} played {count} {move}'s!")
    if not hands[turn]:
        print(f"Player {turn + 1} won!")
        loop = False
    #check for burns
    if prev_hand == [card_nums[move], count] or card_nums[move] == 12:
        print("Burn! Play again!")
        prev_hand = [None, None]
        continue
    prev_hand = [card_nums[move], count]
    turn = (turn + 1) % players