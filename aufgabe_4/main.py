from collections import Counter
import random
from typing import Callable, Dict, List


class Card:

  def __init__(self, rank: str, suit: str, value: int) -> None:
    self.rank: str = rank
    self.suit: str = suit
    self.value: int = value

  def __repr__(self) -> str:
    return f"{self.rank} of {self.suit}"


def create_deck(suits: List[str], ranks: Dict[str, int]) -> List[Card]:
  return [Card(rank, suit, value) for suit in suits for rank, value in ranks.items()]


def draw_hand(deck: List[Card], hand_size: int) -> List[Card]:
  return random.sample(deck, hand_size)


def low_ace_straight(ranks: Dict[str, int], hand_size: int) -> List[int]:
  values = sorted(ranks.values())
  return values[:hand_size - 1] + [values[-1]]


def is_straight(values: List[int], ranks: Dict[str, int], hand_size: int) -> bool:
  sa = sorted(set(values))
  if len(sa) != hand_size:
    return False
  if sa[-1] - sa[0] == hand_size - 1:
    return True
  return sa == low_ace_straight(ranks, hand_size)


def has_flush(hand: List[Card]) -> bool:
  suits = [card.suit for card in hand]
  return len(set(suits)) == 1


def has_straight(hand: List[Card], ranks: Dict[str, int], hand_size: int) -> bool:
  values = [card.value for card in hand]
  return is_straight(values, ranks, hand_size)


def has_straight_flush(hand: List[Card], ranks: Dict[str, int], hand_size: int) -> bool:
  return has_flush(hand) and has_straight(hand, ranks, hand_size)


def has_royal_flush(hand: List[Card], ranks: Dict[str, int], hand_size: int) -> bool:
  highest_values = sorted(ranks.values())[-hand_size:]
  values = sorted(card.value for card in hand)
  return has_flush(hand) and values == highest_values


def has_pattern(hand: List[Card], pattern: List[int]) -> bool:
  counts = sorted(Counter(card.value for card in hand).values(), reverse=True)
  return counts[:len(pattern)] == pattern


def evaluate_hand(hand: List[Card],
                  combinations: Dict[str, Callable[[List[Card]], bool]],
                  default: str) -> str:
  for name, function in combinations.items():
    if function(hand):
      return name
  return default


def simulate_poker(num_games: int,
                   suits: List[str],
                   ranks: Dict[str, int],
                   hand_size: int,
                   combinations: Dict[str, Callable[[List[Card]], bool]],
                   default: str) -> Dict[str, int]:
  statistics: Dict[str, int] = {name: 0 for name in combinations}
  statistics[default] = 0

  deck = create_deck(suits, ranks)
  for _ in range(num_games):
    hand = draw_hand(deck, hand_size)
    combo = evaluate_hand(hand, combinations, default)
    statistics[combo] += 1

  return statistics


def calculate_percent(count: int, total: int) -> float:
  return (count / total) * 100


def print_results(statistics: Dict[str, int], num_games: int) -> None:
  print("Results:")
  for combo, count in statistics.items():
    percent = calculate_percent(count, num_games)
    word = ("times", "time")[count == 1]
    print(f"- {combo:<18}: {count:>8} {word:<5} ({percent:6.2f} %)")


def main() -> None:
  suits: List[str] = ["Hearts", "Diamonds", "Spades", "Clubs"]
  ranks: Dict[str, int] = {
      "2": 2,
      "3": 3,
      "4": 4,
      "5": 5,
      "6": 6,
      "7": 7,
      "8": 8,
      "9": 9,
      "10": 10,
      "Jack": 11,
      "Queen": 12,
      "King": 13,
      "Ace": 14,
  }
  hand_size: int = 5
  default: str = "High Card / Other"

  combinations: Dict[str, Callable[[List[Card]], bool]] = {
      "Royal Flush": lambda h: has_royal_flush(h, ranks, hand_size),
      "Straight Flush": lambda h: has_straight_flush(h, ranks, hand_size),
      "Four of a Kind": lambda h: has_pattern(h, [4]),
      "Full House": lambda h: has_pattern(h, [3, 2]),
      "Flush": has_flush,
      "Straight": lambda h: has_straight(h, ranks, hand_size),
      "Three of a Kind": lambda h: has_pattern(h, [3, 1]),
      "Two Pair": lambda h: has_pattern(h, [2, 2]),
      "Pair": lambda h: has_pattern(h, [2, 1]),
  }

  try:
    num_games = int(input("how many games should be simulated? "))
    if num_games <= 0:
      raise ValueError("this number has to be greater than 0.")

    game_word = {True: "game", False: "games"}[num_games == 1]
    print(f"starting simulation of {num_games:,} {game_word}...\n")

    statistics = simulate_poker(num_games, suits, ranks, hand_size, combinations, default)
    print_results(statistics, num_games)
  except ValueError as e:
    print(f"invalid input: {e}")
  except KeyboardInterrupt:
    print("\nsimulation terminated")


if __name__ == "__main__":
  main()
