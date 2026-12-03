"""
engine.py — Brute-force core logic.

This is the ONLY file you need to edit to plug in your existing
BFS / DFS / CSP password-generation algorithms.

HOW TO WIRE UP YOUR OLD SCRIPT:
1. Drop your old algorithm .py file into the ShowBrute folder,
   next to engine.py (e.g. ShowBrute/old_cracker.py).
2. Uncomment and edit the import line below to match its filename and
   function names.
3. Replace the body of `password_stream()` with calls to your own
   generator(s). It must `yield` one password guess (str) at a time —
   everything else (HTTP requests to Juice Shop, rate handling, stats,
   streaming to the browser) is already wired up in app.py and does not
   need to change.

# from old_cracker import bfs_generate, dfs_generate, csp_generate
"""

import itertools


def password_stream(mode, wordlist_lines=None, charset=None, min_len=1, max_len=4):
    """
    Yields password candidates one at a time.

    mode: "wordlist" or "bruteforce" or "bfs" or "dfs" or "csp"
          (add your own mode names here as you plug in your algorithms)
    """
    if mode == "wordlist":
        for line in wordlist_lines:
            pw = line.strip()
            if pw:
                yield pw

    elif mode == "bruteforce":
        # Simple itertools-based full charset brute force (placeholder).
        # Swap this block for your BFS/DFS/CSP generator, e.g.:
        #
        #   from my_old_cracker import bfs_generate, dfs_generate, csp_generate
        #   if mode == "bfs":
        #       yield from bfs_generate(charset, min_len, max_len)
        #   elif mode == "dfs":
        #       yield from dfs_generate(charset, min_len, max_len)
        #   elif mode == "csp":
        #       yield from csp_generate(charset, min_len, max_len)
        #
        for length in range(min_len, max_len + 1):
            for combo in itertools.product(charset, repeat=length):
                yield "".join(combo)

    else:
        raise ValueError(f"Unknown mode: {mode}")
