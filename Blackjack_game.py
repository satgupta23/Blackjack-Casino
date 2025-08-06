import random

# ---------------------------
# CARD & DECK CONFIGURATION
# ---------------------------

# Suits, ranks, and card values for Blackjack
suits = ('Hearts', 'Diamonds', 'Spades', 'Clubs')
ranks = ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace')
values = {
    'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6, 'Seven': 7, 'Eight': 8,
    'Nine': 9, 'Ten': 10, 'Jack': 10, 'Queen': 10, 'King': 10, 'Ace': 11
}

# ---------------------------
# CARD CLASS
# ---------------------------
class Card:
    """Represents a single playing card with a suit and rank."""
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        self.value = values[rank]

    def __str__(self):
        return f"{self.rank} of {self.suit}"

# ---------------------------
# DECK CLASS
# ---------------------------
class Deck:
    """Represents a full deck of 52 cards."""
    def __init__(self):
        self.all_cards = [Card(suit, rank) for suit in suits for rank in ranks]

    def shuffle(self):
        """Shuffle the deck in place."""
        random.shuffle(self.all_cards)

    def deal_one(self):
        """Deal a single card from the deck."""
        return self.all_cards.pop()

# ---------------------------
# HAND CLASS
# ---------------------------
class Hand:
    """Represents a player's or dealer's hand."""
    def __init__(self):
        self.all_cards = []

    def add_card(self, new_card):
        """Add a card to the hand."""
        self.all_cards.append(new_card)

    def sum_hand(self):
        """Calculate hand value with Ace adjustment for Blackjack rules."""
        total = 0
        aces = 0  # Count aces

        for card in self.all_cards:
            total += card.value
            if card.rank == 'Ace':
                aces += 1

        # Adjust aces from 11 to 1 as needed
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1

        return total

# ---------------------------
# PLAYER MOVE FUNCTION
# ---------------------------
def player_play(player_hand, bol):
    """Handles player's turn logic: hit or stand."""
    c = True
    while c:
        decision = input('Would the player like to hit or stand (H/S)  ')
        if decision not in ['H', 'S']:
            print('Enter H or S  ')
        else:
            c = False

    if decision == 'S':
        print(f'Player decides to stand. Hand value: {player_hand.sum_hand()}')
        bol = False

    if decision == 'H':
        player_hand.add_card(new_deck.deal_one())
        print(f'Player draws: {player_hand.all_cards[-1]}')

        if player_hand.sum_hand() > 21:
            print('PLAYER BUST!')
            bol = False
        else:
            print(f'Player hand sum: {player_hand.sum_hand()}')

    return bol

# ---------------------------
# DEALER MOVE FUNCTION
# ---------------------------
def dealer_play(dealer_hand, d):
    """Dealer hits until hand is at least 17."""
    s = dealer_hand.sum_hand()

    while s < 17:
        dealer_hand.add_card(new_deck.deal_one())
        s = dealer_hand.sum_hand()

    if s > 21:
        print('DEALER BUST!')
    else:
        print(f'Dealer hand sum: {s}')

    return False  # Dealer turn ends

# ---------------------------
# GAME INITIALIZATION
# ---------------------------
a = True
player_amount = 0
rounds_won, rounds_lost, rounds_tied = 0, 0, 0

# Player buy-in
while a:
    inp = input('Enter buy in  ')
    try:
        player_amount = int(inp)
        a = False
    except:
        print('Please enter an integer  ')

game_on = True
while game_on:
    dealer_hand = Hand()
    player_hand = Hand()
    new_deck = Deck()
    new_deck.shuffle()

    # Player bet
    b = True
    while b:
        inp = input('Enter bet amount  ')
        try:
            bet = int(inp)
            if bet > player_amount:
                print('Bet cannot exceed your available money  ')
            else:
                b = False
        except:
            print('Please enter an integer  ')

    # Initial card dealing
    for x in range(2):
        dealer_hand.add_card(new_deck.deal_one())
        player_hand.add_card(new_deck.deal_one())

    print(f'The dealer shows {dealer_hand.all_cards[0]} and a hidden card')
    print(f'Your hand: {player_hand.all_cards[0]} and {player_hand.all_cards[1]}')

    bol = True
    while bol:
        bol = player_play(player_hand, bol)

    ps = player_hand.sum_hand()
    d = True

    # Check immediate player bust
    if ps > 21:
        player_amount -= bet
        print('Dealer wins round by player bust')
        rounds_lost += 1
        d = False

    while d:
        d = dealer_play(dealer_hand, d)

    print('Dealer’s final hand:')
    for item in dealer_hand.all_cards:
        print(item)

    s = dealer_hand.sum_hand()

    # Determine round results
    if s <= 21 and ps <= 21:
        if s < ps:
            player_amount += bet
            print('Player wins round')
            rounds_won += 1
        elif s > ps:
            player_amount -= bet
            print('Dealer wins round')
            rounds_lost += 1
        else:
            print('Round is a push')
            rounds_tied += 1
    elif s > 21 and ps <= 21:
        player_amount += bet
        print('Player wins round by dealer bust')
        rounds_won += 1

    print(f'Player’s current amount: {player_amount}')

    if player_amount == 0:
        print('You are out of money. Game over.')
        break

    # Display stats and ask for replay
    total_rounds = rounds_won + rounds_lost + rounds_tied
    wp = (rounds_won / total_rounds) * 100 if total_rounds else 0
    print(f'Rounds won: {rounds_won}')
    print(f'Rounds lost: {rounds_lost}')
    print(f'Rounds tied: {rounds_tied}')
    print(f'Win probability: {wp:.2f}%')

    pg = input('Would you like to play again? (Y or N)  ')
    if pg == 'N':
        print(f'Thank you for playing. You exit with {player_amount}')
        game_on = False
