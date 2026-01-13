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
Depends on count of 1's and 0's
if n is odd, that mean 1's or 0's count would be odd and that will guarantee win
if n is even, its possible to make someone lose by making their counts both even
WWRONGGG

it only depends on 1's count irrespective of 0's count
if 1's count is odd then always WIN
else always LOSE

xor in case of odd is always 1 otherwise 0

1 0 0 1
1 0 1 1
at third chance ajisai will swap and win

0 0 1 0
1 0 1 1
at first ajisai swaps then mai will swap at last and equalise it
hence draw always

0 1 0 0 1
1 0 0 1 1

"""


def solve():
    n = readint()
    a = readarri()
    b = readarri()
    a1 = a.count(1)
    b1 = b.count(1)
    for i in range(n):
        if a[i] != b[i]:
            if not(i & 1):
                if not(a1 & 1):
                    if b[i] == 1 and a[i] == 0:
                        a[i] = 1
                        b[i] = 0
                        a1 += 1
                        b1 -= 1
                    elif a[i] == 1 and b[i] == 0:
                        a[i] = 0
                        b[i] = 1
                        a1 -= 1
                        b1 += 1
            else:
                if not(b1 & 1):
                    if a[i] == 1 and b[i] == 0:
                        b[i] = 1
                        a[i] = 0
                        b1 += 1
                        a1 -= 1
                    elif b[i] == 1 and a[i] == 0:
                        b[i] = 0
                        a[i] = 1
                        b1 -= 1
                        a1 += 1                    
    if (a1 & 1) and (b1 & 1):
        print("Tie")
        return
    if a1 & 1:
        print("Ajisai")
    elif b1 & 1:
        print("Mai")
    else:
        print("Tie")


def main():
    t = 1
    t = readint()
    for _ in range(t):
        solve()

if __name__ == "__main__":
    main()
