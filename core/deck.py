import random
def build_standard_deck() -> list[dict]: 
    # בונה חפיסת קלפים שלימה
    suite_cards = ["H","C","D","S"]
    cards = ["A","2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    full_deck = []
    for i in suite_cards:
        for j in cards:
            full_deck.append({"rank": j, "suite": i})
    return full_deck




def shuffle_by_suit(deck: list[dict], swaps: int = 5000) -> list[dict]:
    for s in range(swaps):
        index_i = random.randint(0,51)
        is_j_ok = False
        while not is_j_ok:
            index_j = random.randint(0,51)
            card_j = deck[index_j]
            if index_j != index_i:
                if card_j["suite"] == "H":
                    if index_j %5 == 0:
                        is_j_ok = True
                elif card_j["suite"] == "C":
                    if index_j %3 == 0:
                        is_j_ok =True
                elif card_j["suite"] == "D":
                    if index_j %2 == 0:
                        is_j_ok = True
                else: # == "S"
                    if index_j %7 == 0:
                        is_j_ok = True
        deck[index_i], deck[index_j] = deck[index_j], deck[index_i]
    return deck


