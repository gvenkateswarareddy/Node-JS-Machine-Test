import sys
from src.user_main_code import UserMainCode

def _read_ints():
    return list(map(int, sys.stdin.readline().strip().split()))

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        # Demo (3 pages) if no stdin is provided
        no_of_pages = 3
        lst1 = [2, 3, 1]
        lst2 = [3, 0, 0]
        lst3 = [0, 0, 0]
        lst4 = [0, 0, 0]
    else:
        # Generic parser:
        # Expect: no_of_pages then 4 lists, each of length no_of_pages.
        it = iter(data)
        no_of_pages = int(next(it))
        def read_list():
            out = []
            for _ in range(no_of_pages):
                try:
                    out.append(int(next(it)))
                except StopIteration:
                    out.append(0)
            return out
        lst1, lst2, lst3, lst4 = read_list(), read_list(), read_list(), read_list()

    res = UserMainCode.pagerank(no_of_pages, lst1, lst2, lst3, lst4)

    # Print outputs in a simple judge-friendly way (one list per line)
    print(" ".join(map(str, res.output1)))
    print(" ".join(map(str, res.output2)))
    print(" ".join(map(str, res.output3)))
    print(" ".join(map(str, res.output4)))

if __name__ == "__main__":
    main()
