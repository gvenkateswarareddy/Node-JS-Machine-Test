# PageRank Mini Project (Online Judge Template)

This project matches the typical **Mettl / HackerEarth-style** template:

- `Result` class holds 4 outputs (each a `List[float]`)
- `UserMainCode.pagerank(no_of_pages, lst1, lst2, lst3, lst4)` returns a `Result`

## Assumed Input Representation (robust)
Many platforms provide **4 outgoing links per page** as four integer lists (`lst1..lst4`) of length `no_of_pages`.
Each entry is a destination page index (1-based). Use `0` or `-1` when a link is absent.

Example for 3 pages:
- Page 1 links to 2 and 3
- Page 2 links to 3
- Page 3 links to 1
Represented as:
lst1 = [2, 3, 1]
lst2 = [3, 0, 0]
lst3 = [0, 0, 0]
lst4 = [0, 0, 0]

## Outputs
The implementation runs **4 PageRank iterations** (damping=0.85) starting from uniform ranks.
It returns the rank vector after each iteration as output1..output4.

If your judge expects a different number of iterations or damping factor, edit `ITERATIONS` or `DAMPING`
in `src/user_main_code.py`.

## Run Locally
```bash
python main.py
```

`main.py` includes a small demo input if you press Enter (empty stdin).
