class Game():
    def __init__(self, turn='X', tie=False, winner=None):
        self.turn = turn
        self.tie = tie
        self.winner = winner 
        self.board = {
        'a1': None, 'b1': None, 'c1': None,
        'a2': None, 'b2': None, 'c2': None,
        'a3': None, 'b3': None, 'c3': None,
        }
    
    def play_game(self):
        print("Welcome to Tic Tac Toe Python edition!")
        while not self.winner and not self.tie:
            self.render()
            self.get_move()
            self.check_winner()
            self.check_for_tie()
            if not self.winner and not self.tie:
                self.switch_turn()
        self.render()  # show final board


    def print_board(self):
        b = self.board
        print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
  """)
        
    def print_message(self):
        if self.tie == True:
            print('Tie game!')
        elif self.winner:
            print(f'{self.winner} wins the game!')
        else: 
            print(f'Its player {self.turn} turn!')

    def render(self):
        self.print_board()
        self.print_message()

    def get_move(self):
        while True:
            move = input(f'Enter a valid move (example: A1): ').lower()
            if move in self.board and self.board[move] == None:
                self.board[move] = self.turn
                print(f'Board was updated with {move}')
                break
            else:
                print('Your input is invalid')
    
    def check_winner(self):
        if self.board['a1'] and (self.board['a1'] == self.board['b1'] == self.board['c1']):
            self.winner = self.board['a1']
        elif self.board['a2'] and (self.board['a2'] == self.board['b2'] == self.board['c2']):
            self.winner = self.board['a2']
        elif self.board['a3'] and (self.board['a3'] == self.board['b3'] == self.board['c3']):
            self.winner = self.board['a3']
        elif self.board['a1'] and (self.board['a1'] == self.board['b2'] == self.board['c3']):
            self.winner = self.board['a1']
        elif self.board['a3'] and (self.board['a3'] == self.board['b2'] == self.board['c1']):
            self.winner = self.board['a3']
        elif self.board['a1'] and (self.board['a1'] == self.board['a2'] == self.board['a3']):
            self.winner = self.board['a1']
        elif self.board['b1'] and (self.board['b1'] == self.board['b2'] == self.board['b3']):
            self.winner = self.board['b1']
        elif self.board['c1'] and (self.board['c1'] == self.board['c2'] == self.board['c3']):
            self.winner = self.board['c1']

    def check_for_tie(self):
        self.check_winner()
        if None not in self.board.values() and not self.winner:
            self.tie = True
            print('All postions filled, it is a tie!')
    
    def switch_turn(self): 
        turn_map = {'X': 'O', 'O': 'X'} # lookup table
        self.turn = turn_map[self.turn]
        print(f'It is {self.turn} turn')

# game_instance = Game()
# # game_instance.play_game()
# game_instance.print_board()
# game_instance.get_move()
# game_instance.check_winner()
# game_instance.check_for_tie()
# game_instance.switch_turn()

game_instance = Game()
game_instance.play_game()
