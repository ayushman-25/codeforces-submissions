import os, sys
from io import BytesIO, IOBase
from collections import *
from itertools import *
from math import *
from queue import *
from heapq import *
from bisect import *
from functools import *

BUFSIZE = 8192

class FastIO(IOBase):
    newlines = 0
    def __init__(self, file):
        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None

    def read(self):
        while True:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            if not b:
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines = 0
        return self.buffer.read()

    def readline(self):
        while self.newlines == 0:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines -= 1
        return self.buffer.readline()

    def flush(self):
        if self.writable:
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)

class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: self.buffer.write(s.encode("ascii"))
        self.read = lambda: self.buffer.read().decode("ascii")
        self.readline = lambda: self.buffer.readline().decode("ascii")

sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")
readint = lambda: int(sys.stdin.readline().rstrip("\r\n"))
readints = lambda: map(int, sys.stdin.readline().rstrip("\r\n").split())
readstr = lambda: sys.stdin.readline().rstrip("\r\n")
readstrs = lambda: map(str, sys.stdin.readline().rstrip("\r\n").split())
readarri = lambda: [int(_) for _ in sys.stdin.readline().rstrip("\r\n").split()]
readarrs = lambda: [str(_) for _ in sys.stdin.readline().rstrip("\r\n").split()]


"""
Ok so, we need to divide array (2n) in 2 subsq with size n
having distinct elements with odd number of subsquences

need to maximixe function(n) -> denote number of dist. elements
with an odd number of occurrences in seq b..

maximize f(a) + f(b)..

3 3 7 6 3 7 8 7 ->
3 3 3 6 7 7 7 8
- - - -|- - - - 

9 9 9 7 7 7 9 7 7 7 ->
7 7 7 7 7 7 9 9 9 9
- - - - -|- - - - -

does it depend upon n's parity? even or odd

if n is even, all same elements, then 0
2 2 2 2

2 2 2 2 3 3

if an element occurs more than or equal to n times then what?

if a number is occuring odd number of times, then try to put all of it in seingle subsq
otherwise, odd and even count will be conisdered
"""


def solve():
    n = readint()
    arr = readarri()
    x = y = z = 0
    cnt = Counter(arr)
    for i in cnt.keys():
        if cnt[i] == 0:
            continue
        if (cnt[i] & 1):
            x += 1
        elif (cnt[i] % 4):
            y += 1
        else:
            z += 1
    ans = x + 2 * y + 2 * z
    if z & 1 and not x:
        ans -= 2
    print(ans)


def main():
    t = 1
    t = readint()
    for _ in range(t):
        solve()

if __name__ == "__main__":
    main()
