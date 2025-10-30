from core import deck as d, game_logic
if __name__ == "__main__":
    deck = d.build_standard_deck()
    shuffled_deck = d.shuffle_by_suit(deck)
    player = {"hand": []}
    dealer = {"hand": []}
    game_logic.run_full_game(deck, player, dealer)