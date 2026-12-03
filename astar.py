import numpy as np
from queue import PriorityQueue

class Puzzle:
    def __init__(self, start, goal):
        self.start, self.goal = start, goal

    def moves(self, s):
        x, y = np.where(s == 0)
        result = []
        for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
            a, b = x+dx, y+dy
            if 0 <= a < 3 and 0 <= b < 3:
                n = s.copy()
                n[x,y], n[a,b] = n[a,b], n[x,y]
                result.append(n)
        return result

    def solve(self):
        q = PriorityQueue()
        q.put((0, 0, self.start, []))
        visited = set()
        count = 0

        while not q.empty():
            f, _, s, path = q.get()

            if np.array_equal(s, self.goal):
                return path + [s]

            if str(s) in visited:
                continue
            visited.add(str(s))

            for n in self.moves(s):
                if str(n) not in visited:
                    count += 1
                    g = len(path) + 1
                    h = np.count_nonzero(n != self.goal)
                    f = g + h
                    q.put((f, count, n, path+[s]))

        return None

start = np.array([[2,8,1], [0,4,3], [7,6,5]])
goal = np.array([[1,2,3], [8,0,4], [7,6,5]])

solution = Puzzle(start, goal).solve()

if solution:
    for s in solution:
        print(s)
    print("No of moves:", len(solution)-1)
else:
    print("No solution found.")
