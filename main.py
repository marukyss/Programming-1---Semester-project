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
    """
      A class that holds current game and players in it.
    """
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
        """
        Method that checks stop condition, prints out the winner and asks the player whether to create the new game.
        """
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
        """
        Method that randomly chooses one letter from the defined dictionary.
        :return:
            chr: randomly chosen letter
        """
        letter = random.choice(list(values_of_letters))
        return letter

    def _return_condition(self):
        return_condition = input('Would you like to return? [Y]es/[N]o')
        if return_condition == 'Y':
            return True
        return False

    def _is_valid_word(self, word):
        return word in VALID_WORDS

    def _has_letters(self, needed_letters):
        """
        Method that checks if a player has needed letters for the word that he wants to place on the board.
        :param needed_letters: letters needed for the word.
        :return:
            bool: True - if player has needed letters, False - if not.
        """
        player = self._get_player()
        temp_letters = list(player.letters)
        for c in needed_letters:
            if c in temp_letters:
                temp_letters.remove(c)
            else:
                return False
        return True

    def _remove_letters(self, needed_letters):
        """
        Method that simultaneously removes used letters and fetches new.
        :param needed_letters: letters needed for the word.
        """
        player = self._get_player()
        for letter in needed_letters:
            player.letters.remove(letter)
            player.letters.append(self.draw_letter())

    def _place_word(self, word, direction, row, column, needed_letters):
        """
        Method that places word on the board and increases the player's score.
        :param word: the word to place.
        :param direction: direction of the word (horizontal or vertical).
        :param row: starting row.
        :param column: starting column.
        :param needed_letters: letters needed for the word.
        """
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
        """
        Method that analyses whether it is possible or not to place a word on a given position in that direction.
        :param word: a word to place.
        :param direction: direction of the word (horizontal or vertical).
        :param row: starting row.
        :param column: starting column.
        :return: If it is possible to place a word, then return array needed_letters. Otherwise - return None.
        """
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
        """
        Method that asks for direction and position of the starting letter and analyses if the word can be fitted within the board.
        :param word: a word to place.
        :return: False - if return_condition is satisfied, True - if the word was successfully placed.
        """
        while True:
            direction = input('Which direction will the word face? [H]orizontal/[V]ertical').upper()
            if direction == 'H' or direction == 'V':
                break
            print('Incorrect direction.')

        while True:
            try:
                position = input('Enter the position of the starting letter.')
                row, column = ord(position[0]) - ord('a'), int(position[1:])

                if row < 0 or row > 9 or column > 9 or column < 0:
                    raise IndexError

            except (ValueError, IndexError):
                print('Incorrect position.')
                if self._return_condition():
                    return False
                continue

            analysis = self._analyse_placement(word, direction, row, column)
            if analysis is None:
                print('Impossible to place a word here.' , row, column, word)
                if self._return_condition():
                    return False
                continue

            self._place_word(word, direction, row, column, analysis)
            return True


    def create_word(self):
        """
        Method that asks a player for the word he would like to place and checks whether this word is valid. Also, tries
        to place this word.
        :return: False - if another method fails to place a word and _return_condition is true, otherwise - True.
        """
        while True:
            word_to_place = input('Which word do you want to place?').upper()

            if not self._is_valid_word(word_to_place):
                print('This word does not exist.')
                if self._return_condition():
                    return False
                continue

            if not self._word_placement(word_to_place):
                print('Failed to place a word.')
                if self._return_condition():
                    return False
                continue
            break
        return True

    def change_letter(self):
        """
        Method that asks user for the letter and arbitrary changes it to another.
        """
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
        """
        Method that handles the player's action and calls other methods depending on the chosen action.
        :param action: p(pass), w(write a word) or c(change a letter).
        :return: True - if player's action is among predefined, otherwise - False.
        """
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
    """
    A class that holds a player and his properties, such as turn, letters and score.
    """
    def __init__(self, turn, letters, score):
        self.turn = turn
        self.letters = letters
        self.score = score

class Board:
    """
    A class that holds game's board.
    """
    def __init__(self, size = 10):
        self.size = size
        self.grid = list(['*'] * self.size for _ in range(self.size))

    def display(self):
        """
        Method that displays the current state of the board.
        """
        line_row = '  ' + ' '.join(list(str(x) for x in range(self.size)))
        print(line_row)

        for i, row in enumerate(self.grid):
            character = chr(ord('a') + i)
            print(f'{character}'+ ' ' + " ".join(row))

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