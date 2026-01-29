#  User documentation

A simplified digital version of the board game called "Scrabble".

## Introduction

---

Scrabble is a word game in which two to four players score points by placing tiles, 
each bearing a single letter, onto a game board divided into a 15×15 grid of squares. 
The tiles must form words that, in crossword fashion, read left to right in rows or 
downward in columns and are included in a standard dictionary or lexicon.

## Requirements

---
**Programming language + version:** Python 3.12.6

**Used libraries:** nltk, random, sys

**Start of the program:** To start the game, run *python main.py*.

## Game Rules

---
The grid of the size 10 × 10 is given. There are two players and
each holds 7 tiles with arbitrary letters on them. Each letter is 
mapped to some value. On each turn a player is asked to choose one
of the three possible actions: to skip a turn, to place a word on 
a board or to change one of the letters.

* If there are three consecutive skips, the game automatically stops.
* If the player chooses to place a word, then at first the word is 
validated. After that, player is asked to give the starting position
and direction of the word (for ex. 'b4', 'H"). If it is possible to 
put a word here, then the board is updated, if no - player asked to
return or try once more.
* If the player chooses to change the letter, then one letter is
taken randomly from the defined list of letters.

After each successful turn the values of the used letters are added 
to the player's sum. The winner is the player with the biggest sum,
after the game is finished.