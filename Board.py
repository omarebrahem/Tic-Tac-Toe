class Board:
    #create a board array
    def __init__(self):
        self.cells = []

        for row in range(3):
            current_row = []

            for col in range(3):
                current_row.append(' ')

            self.cells.append(current_row)


    #for dispaly the board
    def display(self):
        for i in range(3):
            for j in range(3):
                print(self.cells[i][j])


    #if the move is correct 
    def is_availavle_move(self, row, col):
        #if invalid input
        if row < 0 or row > 2:
            return False
        if col < 0 or col > 2:
            return False

        #if their is another value at this position
        if self.cells[row][col] != ' ':
            return False
        #if the move is correc return true
        return True


    #make a move
    def move(self, row, col, symbol):
        #check if its a valid move first
        if not self.is_availavle_move(row, col):
            return False

        self.cells[row][col] = symbol
        return True


    #check if their is a winner
    def check_winner(self):
        #check in rows 
        for i in range(3):
            if (self.cells[i][0] != ' ' and 
            self.cells[i][0] == self.cells[i][1] == self.cells[i][2]):
                return self.cells[i][0]
                 
        #check in colmuns
        for col in range(3):
             if (self.cells[0][col] != ' ' and
             self.cells[0][col] == self.cells[1][col] == self.cells[2][col]):
                 return self.cells[0][col]
             
        #check diagonal
        if (self.cells[0][0] != ' ' and 
        self.cells[0][0] == self.cells[1][1] == self.cells[2][2]):
            return self.cells[0][0]

        #check the other diagonla
        if (self.cells[0][2] != ' ' and
        self.cells[0][2] == self.cells[1][1] == self.cells[2][0]):
            return self.cells[0][2]

        #if thier is no winner
        return None

    #check if the board is full
    def is_full(self):
        for i in range(3):
            for j in range(3):
                #if their any empty value then its not full
                if self.cells[i][j] == ' ':
                    return False
        return True

    #reset the board
    def reset(self):
        for i in range(3):
            for j in range(3):
                self.cells[i][j] = ' '


#player class to store his data
class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol
