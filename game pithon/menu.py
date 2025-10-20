from cheas import chess
from main import aimmap
from tetris import tetris
a = int(input('1 - тетрис\n2 - шахматы\n3 - тренировка аима\n'))
if a == 1:
    tetris()
elif a == 2:
    chess()
elif a == 3:
    aimmap()
else:
    print('нахуй иди зрение купи')