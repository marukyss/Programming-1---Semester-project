import random
import sys

import nltk
nltk.download("words")
from nltk.corpus import words
VALID_WORDS = set(w.upper() for w in words.words())

list_of_letters = list((chr(c) for c in range(65, 91)))
values = [1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10]

values_of_letters = dict(zip(list_of_letters, values))

class Game:
    def __init__(self):
        self.player1 = Player(True, [], 0)
        self.player2 = Player(False, [], 0)
        self.stop_condition = 0
        self.board = Board()

    def _get_player(self):
        if self.player1.turn:
            return self.player1
        return self.player2

    def stop_game(self):
        if self.stop_condition == 3:
            print(f'Game over!')
            if self.player1.score > self.player2.score:
                print(f'Player 1 wins with score: {self.player1.score}')
            elif self.player2.score > self.player1.score:
                print(f'Player 2 wins with score: {self.player2.score}')
            else:
                print(f'Tie with score {self.player1.score}')
            answer = input("Do you want to play once more? [Y]es/[N]o")
            main() if answer == 'Y' else sys.exit()
        return True

    def draw_letter(self):
        letter = random.choice(list(values_of_letters))
        return letter

    def _is_valid_word(self, word):
        return word in VALID_WORDS

    def _has_letters(self, needed_letters):
        player = self._get_player()
        for c in needed_letters:
            if c not in player.letters:
                return False
        return True

    def _remove_letters(self, needed_letters):
        player = self._get_player()
        for letter in needed_letters:
            player.letters.remove(letter)
            player.letters.append(self.draw_letter())

    def _place_word(self, word, direction, row, column, needed_letters):
        self._remove_letters(needed_letters)

        for i, character in enumerate(word):
            r = row + i if direction == 'V' else row
            c = column + i if direction == 'H' else column

            if self.board.grid[r][c] == '*':
                self.board.grid[r][c] = character

        player = self._get_player()
        for letter in needed_letters:
            player.score += values_of_letters[letter]

    def _analyse_placement(self, word, direction, row, column):
        if direction == 'H' and column + len(word) > self.board.size:
            return None
        elif direction == 'V' and row + len(word) > self.board.size:
            return None

        needed_letters=[]
        for i, character in enumerate(word):
            r = row + i if direction == 'V' else row
            c = column + i if direction == 'H' else column

            if self.board.grid[r][c] == '*':
                needed_letters.append(character)
            elif self.board.grid[r][c] != character:
                return None

        if not self._has_letters(needed_letters):
            return None
        return needed_letters

    def _word_placement(self, word):
        while True:
            direction = input('Which direction will the word face? [H]orizontal/[V]ertical').upper()
            if direction == 'H' or direction == 'V':
                break
            print('Incorrect direction.')

        while True:
            try:
                row = int(input('Specify the row of the starting letter.'))
                column = int(input('Specify the column of the starting letter.'))
            except ValueError:
                print('Row and column must be numbers.')
                continue

            analysis = self._analyse_placement(word, direction, row, column)
            if analysis is None:
                print('Impossible to place a word here.')
                continue

            self._place_word(word, direction, row, column, analysis)
            return True


    def create_word(self):
        while True:
            word_to_place = input('Which word do you want to place?').upper()

            if not self._is_valid_word(word_to_place):
                print('This word does not exist.')
                continue

            if not self._word_placement(word_to_place):
                print('Failed to place a word.')
                continue
            break
        return True

    def change_letter(self):
        player = self._get_player()

        while True:
            change = input('Which letter do you want to change?')
            if change in player.letters:
                for l in range(len(player.letters)):
                    if change == player.letters[l]:
                        player.letters[l] = self.draw_letter()
                        break
                break
            print(f"Such letter does not exist among yours. Try one more time")

    def player_activity_handler(self, action):
        match action:
            case 'p':
                self.stop_condition += 1
                return True
            case 'w':
                if self.create_word():
                    self.stop_condition = 0
                return True
            case 'c':
                self.change_letter()
                return True
            case _:
                return False

    def player_move(self):
        self.player1.turn, self.player2.turn = not self.player1.turn, not self.player2.turn

class Player:
    def __init__(self, turn, letters, score):
        self.turn = turn
        self.letters = letters
        self.score = score

class Board:
    def __init__(self, size = 10):
        self.size = size
        self.grid = list(['*'] * self.size for _ in range(self.size))

    def display(self):
        line_row = '  ' + ' '.join(list(str(x) for x in range(self.size)))
        print(line_row)

        for i, row in enumerate(self.grid):
            print(f'{i}'+ ' ' + " ".join(row))

        print('\n')

def main():
    game = Game()
    game.player1.letters = [game.draw_letter() for _ in range(7)]
    game.player2.letters = [game.draw_letter() for _ in range(7)]
    game.board.display()

    while True:
        print(f"Player 1: {" ".join(list(game.player1.letters))}")
        print(f"Player 2: {" ".join(list(game.player2.letters))}")
        while True:
            action = input("Do you want p(pass), w(write a word) or c(change a letter)?")
            if game.player_activity_handler(action):
                break

        game.player_move()
        game.board.display()
        game.stop_game()

if __name__ == '__main__':
    main()