from main import Card, create_deck, draw_hand, is_straight, has_flush, has_royal_flush, has_pattern, calculate_percent


def get_ranks():
  return {"2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8,
          "9": 9, "10": 10, "Jack": 11, "Queen": 12, "King": 13, "Ace": 14}


def get_suits():
  return ["Hearts", "Diamonds", "Spades", "Clubs"]


def test_create_deck():
  deck = create_deck(get_suits(), get_ranks())
  assert len(deck) == 52


def test_draw_hand():
  deck = create_deck(get_suits(), get_ranks())
  hand = draw_hand(deck, 5)
  assert len(hand) == 5


def test_is_straight():
  assert is_straight([5, 6, 7, 8, 9], get_ranks(), 5) == True
  assert is_straight([14, 2, 3, 4, 5], get_ranks(), 5) == True
  assert is_straight([2, 3, 4, 5, 7], get_ranks(), 5) == False


def test_has_flush():
  hand = [Card("2", "Hearts", 2), Card("5", "Hearts", 5), Card("9", "Hearts", 9),
          Card("Jack", "Hearts", 11), Card("King", "Hearts", 13)]
  assert has_flush(hand) == True


def test_no_flush():
  hand = [Card("2", "Hearts", 2), Card("5", "Clubs", 5), Card("9", "Hearts", 9),
          Card("Jack", "Hearts", 11), Card("King", "Hearts", 13)]
  assert has_flush(hand) == False


def test_has_royal_flush():
  hand = [Card("10", "Spades", 10), Card("Jack", "Spades", 11), Card("Queen", "Spades", 12),
          Card("King", "Spades", 13), Card("Ace", "Spades", 14)]
  assert has_royal_flush(hand, get_ranks(), 5) == True


def test_four_of_a_kind():
  hand = [Card("2", "Hearts", 2), Card("2", "Clubs", 2), Card("2", "Spades", 2),
          Card("2", "Diamonds", 2), Card("9", "Hearts", 9)]
  assert has_pattern(hand, [4]) == True


def test_full_house():
  hand = [Card("3", "Hearts", 3), Card("3", "Clubs", 3), Card("3", "Spades", 3),
          Card("9", "Diamonds", 9), Card("9", "Hearts", 9)]
  assert has_pattern(hand, [3, 2]) == True
  assert has_pattern(hand, [3, 1]) == False


def test_pair():
  hand = [Card("4", "Hearts", 4), Card("4", "Clubs", 4), Card("7", "Spades", 7),
          Card("9", "Diamonds", 9), Card("King", "Hearts", 13)]
  assert has_pattern(hand, [2, 1]) == True
  assert has_pattern(hand, [2, 2]) == False


def test_calculate_percent():
  assert calculate_percent(1, 4) == 25.0
  assert f"{calculate_percent(1, 3):.2f}" == "33.33"
