from Board import Board, Player
from AI import AI


class Game:

    def __init__(self):
        self.board = Board()
        self.player = Player("Omar", 'X')
        ai_sybol = 'O' if self.player.symbol == 'X' else 'X'
        self.ai = AI("Computer", ai_sybol)

        self.current_turn = self.player
        self.game_over = False


    #check if the game is done (win or draw)
    def game_done(self):
        #if their is a winner return him
        winner = self.board.check_winner()
        if winner:
            return winner

        #if board is full without winner then its draw
        if self.board.is_full():
            return 'Draw'

        #return none if notging
        return None

        
    #when its player turn 
    def player_turn(self, row, col):
           #check and move
           if self.board.move(row, col, self.player.symbol):
               #return true if it move
               return True
           #false if the move is false 
           return False

    #switch turn from player to computer and so on 
    def switch_turn(self):
        if self.current_turn == self.player:
            self.current_turn = self.ai
        else:
            self.current_turn = self.player

    #when its computer turn
    def computer_turn(self):
        move = self.ai.get_best_move(self.board)
        row, col = move
        self.board.move(row, col, self.ai.symbol)

    #the game loop 
    def GameLoop(self, row, col):
        #check if the fgame is over
        if self.game_over:
            return True

        #if the game is done (win or draw)
        if self.game_done():
            self.game_over = True
            return True

        #if its not palyer turn
        if self.current_turn != self.player:
            return False

        #the player move
        if not self.player_turn(row, col):
            return False

        #check if he win or the board is full
        if self.game_done() is not None:
            self.game_over = True
            return True

        #switch to computer turn
        self.switch_turn()

        #the compuer move
        self.computer_turn()

        #check if its  awin or the board is full
        if self.game_done() is not None:
            self.game_over = True
            return True

        #switch the turn to the player again
        self.switch_turn()

        return True
