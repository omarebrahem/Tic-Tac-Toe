import tkinter 
from Game import Game

class Gui:
    def __init__(self):
        self.game = Game()
        self.win = tkinter.Tk()
        self.win.title("Tic tac toe")
        self.buttons = []

        for row in range(3):
            b_row = []
            for col in range(3):
                button = tkinter.Button(
                    self.win,
                    text='',
                    font=('Arial', 50, 'bold'),
                    command=lambda r = row, c = col: self.button_clicked(r, c)
                )
                button.grid(row=row, column=col, sticky = 'nsew')
                b_row.append(button)
            self.buttons.append(b_row)

        for i in range(3):
            self.win.grid_rowconfigure(i, weight=1)
            self.win.grid_columnconfigure(i, weight=1)


    def button_clicked(self, row, col):
        self.game.GameLoop(row, col)
        self.update_window()

    def update_window(self):
        for row in range(3):
            for col in range(3):
                symbol = self.game.board.cells[row][col]
                self.buttons[row][col].config(text=symbol)

    def run(self):
        self.win.mainloop()
