# Python-Blackjack-Game

A Blackjack game built with Python and Pygame. Place your bets, play against the dealer, and see charts of your results when the game ends.

## Features

- Betting system: start with $200 and type in your bet each round
- Hit, Stand, Double, and Split (one split per round)
- Natural Blackjack pays 3:2
- Dealer draws until reaching 17
- Aces count as 11 or 1 automatically
- Background music and card graphics
- Game ends when you run out of money
- End-of-game charts (Matplotlib)
  - Pie chart of user wins, dealer wins, and ties
  - Line chart of your money over time

 ## Requirements

 - Python 3.8+
 - [Pygame](https://www.pygame.org/)
 - [Matplotlib](https://matplotlib.org/)

## Installation

```bash
git clone https://github.com/PigPaste/Python-Blackjack-Game.git
cd Python-Blackjack-Game
pip install -r requirements.txt
```

## How to run

```bash
python Blackjack.py
```

Run it from the project folder so the game can find its image and audio files.

## How to Play

1. Type your bet using the number keys, then press **Enter** (Backspace deletes)
2. You and the dealer each get two cards. The dealer's second card stays hidden until the round ends
3. Click a button:
   - **Hit**: Take another card
   - **Stand**: Keep your hand and let the dealer play
   - **Double**: Double your bet, take exactly one more card, then the dealer plays (only available on your first move with enough money)
   - **Split**: If your first two cards have the same value, split them into two hands (needs enough money for a second bet)
4. Click **Deal** to start the next round
5. Close the window or go bankrupt to end the game and see your stats

## Project Files

```
Blackjack.py          # main game
Casino.png            # table background
backcard.png          # card back for the dealer's hidden card
casinomusic.mp3       # background music
C2.png, SK.png ...    # card images, named suit + rank (C, S, H, D + A, 2-10, J, Q, K)
requirements.txt
```

## Notes

- Cards are drawn at random with replacement
- Card images must be named like 'HA.png' (Ace of Hearts) or 'D10.png' (10 of Diamonds)
