from Board import Board, Player
from AI import AI


class Game:

    def __init__(self):
        self.board = Board()
        self.player = Player("Omar", 'X')
        self.ai = AI("Computer", 'O')

        self.current_turn = self.player
        self.game_over = False


    #check if the game is done (win or draw)
    def game_done(self):
        if self.board.check_winner() or self.board.is_full():
            return True
        return False
        
    
    def player_turn(self, row, col):
        if self.board.is_valid_move(row, col):
            self.board.cells[row][col] = self.player.symbol
    
    def switch_turn(self):
        if self.current_turn = self.Player:
            self.current_turn = 


    def computer_turn(self, row, col):
        pass

    def start(self):
        pass