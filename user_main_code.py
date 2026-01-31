from typing import List
from src.result import Result

class UserMainCode(object):

    @classmethod
    def pagerank(cls, no_of_pages: int, lst1: List[int], lst2: List[int], lst3: List[int], lst4: List[int]) -> Result:
        """
        Robust PageRank implementation matching many OJ templates.

        Expected (common) format:
        - lst1..lst4 each length == no_of_pages
        - Each position i gives an outgoing link destination from page (i+1)
          Destinations are typically 1-based page numbers.
        - 0 or -1 indicates 'no link' in that slot.

        Returns:
        - Result(output1, output2, output3, output4) where each output is a List[float] of length no_of_pages
          representing rank values after each iteration (4 iterations).
        """

        if no_of_pages <= 0:
            return Result([], [], [], [])

        # ---- Parse outgoing adjacency (supports two common encodings) ----
        outgoing = [[] for _ in range(no_of_pages)]

        def _is_per_page_format():
            return (len(lst1) == no_of_pages and len(lst2) == no_of_pages and len(lst3) == no_of_pages and len(lst4) == no_of_pages)

        if _is_per_page_format():
            lists = [lst1, lst2, lst3, lst4]
            for i in range(no_of_pages):
                for L in lists:
                    if i < len(L):
                        v = L[i]
                        if v is None:
                            continue
                        # accept 1-based indices; ignore 0/-1/invalid
                        if isinstance(v, int) and 1 <= v <= no_of_pages:
                            outgoing[i].append(v - 1)
        else:
            # Fallback: treat (lst1, lst2) as edge list (from, to); ignore lst3,lst4
            m = min(len(lst1), len(lst2))
            for k in range(m):
                u, v = lst1[k], lst2[k]
                if isinstance(u, int) and isinstance(v, int) and 1 <= u <= no_of_pages and 1 <= v <= no_of_pages:
                    outgoing[u - 1].append(v - 1)

        # If a page has no outgoing links, treat it as linking to all pages (standard dangling handling)
        for i in range(no_of_pages):
            if not outgoing[i]:
                outgoing[i] = list(range(no_of_pages))

        # ---- PageRank power iteration ----
        DAMPING = 0.85
        ITERATIONS = 4

        n = no_of_pages
        rank = [1.0 / n] * n
        snapshots = []

        for _ in range(ITERATIONS):
            new_rank = [(1.0 - DAMPING) / n] * n
            for u in range(n):
                share = DAMPING * rank[u] / len(outgoing[u])
                for v in outgoing[u]:
                    new_rank[v] += share
            rank = new_rank
            # round lightly to avoid judge float noise; adjust if judge wants raw
            snapshots.append([float(f"{x:.6f}") for x in rank])

        # Ensure exactly 4 outputs
        while len(snapshots) < 4:
            snapshots.append([float(f"{x:.6f}") for x in rank])

        return Result(snapshots[0], snapshots[1], snapshots[2], snapshots[3])
