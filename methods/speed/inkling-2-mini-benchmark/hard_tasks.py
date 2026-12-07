"""Harder auto-graded set (answers computed in Python, code tests checked against reference impls)."""
HARD_MATH = {
    "h1": ("How many lattice paths go from (0,0) to (10,10) using unit steps right or up that never go above the line y = x?", 16796),
    "h2": ("How many integers from 1 to 1,000,000 inclusive are perfect squares or perfect cubes (or both)?", 1090),
    "h3": ("What is the smallest positive integer n such that n! ends in at least 1000 zeros?", 4005),
    "h4": ("In how many ways can a 2x10 board be tiled using 1x2 dominoes (either orientation) and 2x2 squares?", 683),
    "h5": ("What is the sum of the decimal digits of 2^100?", 115),
    "h6": ("How many subsets of {1, 2, ..., 15} (including the empty set) have an element sum divisible by 5?", 6560),
    "h7": ("How many integers k with 1 <= k <= 2000 satisfy gcd(k, 2000) = 1 and k ≡ 3 (mod 7)?", 115),
    "h8": ("How many 5-card poker hands from a standard 52-card deck contain exactly two pair (two cards of one rank, two of another rank, and a fifth card of a third rank)?", 123552),
}
HARD_CODE = {
    "hc1": ("Write a Python function `is_match(s: str, p: str) -> bool` implementing full-string regex matching where '.' matches any single character and '*' matches zero or more of the preceding element. No `re` module.",
            "assert is_match('aa','a') is False\nassert is_match('aa','a*') is True\nassert is_match('ab','.*') is True\nassert is_match('aab','c*a*b') is True\nassert is_match('mississippi','mis*is*p*.') is False\nassert is_match('','a*b*') is True\nassert is_match('ab','.*c') is False"),
    "hc2": ("Write a Python function `parse_bool(expr: str) -> bool` evaluating expressions over 't' (true), 'f' (false), '!(e)', '&(e1,e2,...)' and '|(e1,e2,...)', nested arbitrarily, with no spaces.",
            "assert parse_bool('!(f)') is True\nassert parse_bool('|(f,t)') is True\nassert parse_bool('&(t,f)') is False\nassert parse_bool('|(&(t,f,t),!(t))') is False\nassert parse_bool('&(|(f,t),!(&(t,f)))') is True\nassert parse_bool('t') is True"),
    "hc3": ("Write a Python function `largest_rectangle(h: list[int]) -> int` returning the area of the largest rectangle in a histogram with bar heights h (bar width 1). Must be O(n).",
            "assert largest_rectangle([2,1,5,6,2,3])==10\nassert largest_rectangle([2,4])==4\nassert largest_rectangle([])==0\nassert largest_rectangle([6,2,5,4,5,1,6])==12\nassert largest_rectangle([1,1,1,1])==4"),
    "hc4": ("Write a Python function `min_window(s: str, t: str) -> str` returning the shortest substring of s containing every character of t including duplicates (return '' if none; if several of the same minimal length, return the leftmost).",
            "assert min_window('ADOBECODEBANC','ABC')=='BANC'\nassert min_window('a','a')=='a'\nassert min_window('a','aa')==''\nassert min_window('aa','aa')=='aa'\nassert min_window('cabwefgewcwaefgcf','cae')=='cwae'"),
}
