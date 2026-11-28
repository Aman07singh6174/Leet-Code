
from collections import deque

class Solution:
    def minMoves(self, classroom: list[str], energy: int) -> int:
        m, n = len(classroom), len(classroom[0])

        litter = {}
        sx = sy = 0
        count = 0

        for i in range(m):
            for j in range(n):
                c = classroom[i][j]

                if c == 'S':
                    sx, sy = i, j
                elif c == 'L':
                    litter[(i, j)] = 1 << count
                    count += 1

        target = (1 << count) - 1

        q = deque([(sx, sy, energy, 0, 0)])
        visited = {(sx, sy, energy, 0)}

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while q:
            x, y, e, mask, moves = q.popleft()

            if mask == target:
                return moves

            if e == 0:
                continue

            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if not (0 <= nx < m and 0 <= ny < n):
                    continue

                c = classroom[nx][ny]

                if c == 'X':
                    continue

                ne = e - 1
                nm = mask

                if c == 'L':
                    nm |= litter[(nx, ny)]

                if c == 'R':
                    ne = energy

                state = (nx, ny, ne, nm)

                if state not in visited:
                    visited.add(state)
                    q.append((nx, ny, ne, nm, moves + 1))

        return -1
