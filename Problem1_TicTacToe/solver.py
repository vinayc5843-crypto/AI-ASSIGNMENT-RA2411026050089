# Tic-Tac-Toe AI using Minimax with Alpha-Beta Pruning

class TicTacToeAI:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.ai_player = 'O'
        self.human_player = 'X'

    def is_winner(self, board, player):
        wins = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
        return any(all(board[i] == player for i in w) for w in wins)

    def get_best_move(self):
        best_score = -float('inf')
        move = -1
        for i in range(9):
            if self.board[i] == ' ':
                self.board[i] = self.ai_player
                score = self.minimax(self.board, 0, -float('inf'), float('inf'), False)
                self.board[i] = ' '
                if score > best_score:
                    best_score = score
                    move = i
        return move

    def minimax(self, board, depth, alpha, beta, is_max):
        if self.is_winner(board, self.ai_player): return 10 - depth
        if self.is_winner(board, self.human_player): return depth - 10
        if ' ' not in board: return 0

        if is_max:
            best = -float('inf')
            for i in range(9):
                if board[i] == ' ':
                    board[i] = self.ai_player
                    best = max(best, self.minimax(board, depth + 1, alpha, beta, False))
                    board[i] = ' '
                    alpha = max(alpha, best)
                    if beta <= alpha: break
            return best
        else:
            best = float('inf')
            for i in range(9):
                if board[i] == ' ':
                    board[i] = self.human_player
                    best = min(best, self.minimax(board, depth + 1, alpha, beta, True))
                    board[i] = ' '
                    beta = min(beta, best)
                    if beta <= alpha: break
            return best

if __name__ == "__main__":
    game = TicTacToeAI()
    print("AI thinking...")
    move = game.get_best_move()
    print(f"AI suggests move at index: {move}")
