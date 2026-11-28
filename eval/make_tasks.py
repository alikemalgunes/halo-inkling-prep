"""Curated eval task generator: 28 task families x 5 variants = 140 tasks.
Appends to tasks.jsonl until 150 total. Expected values are computed here,
so tests are consistent by construction. Eval only - never used for training.
"""
import json
import pathlib

OUT = pathlib.Path(__file__).with_name("tasks.jsonl")


def T(name, args, expected):
    a = ", ".join(repr(x) for x in args)
    return f"assert {name}({a}) == {expected!r}"


def m_add(i):
    k = [2, 3, 5, 7, 10][i]; n = f"add_const_{k}"
    return n, f"Write a function {n}(x) that returns x plus {k}.", [
        T(n, (v,), v + k) for v in (0, 1, -3)]


def m_mul(i):
    k = [2, 3, 4, 5, 10][i]; n = f"mul_const_{k}"
    return n, f"Write a function {n}(x) that returns x multiplied by {k}.", [
        T(n, (v,), v * k) for v in (3, 0, -2)]


def m_sum_to(i):
    n = f"sum_to_{i}"
    return n, f"Write a function {n}(n) that returns the sum of integers from 1 to n inclusive. Return 0 if n is 0 or negative.", [
        T(n, (v,), sum(range(1, v + 1))) for v in (0, 5, 10)]


def m_count_char(i):
    c = "aeiou"[i]; n = f"count_char_{c}"
    return n, f"Write a function {n}(s) that returns how many times the letter '{c}' appears in s.", [
        T(n, (s,), s.count(c)) for s in ("banana", "hello world", "")]


def m_remove_char(i):
    c = "aeiou"[i]; n = f"remove_char_{c}"
    return n, f"Write a function {n}(s) that returns s with every '{c}' removed.", [
        T(n, (s,), s.replace(c, "")) for s in ("banana", "AEIOU", "abc")]


def m_repeat(i):
    k = [2, 3, 4, 5, 6][i]; n = f"repeat_str_{k}"
    return n, f"Write a function {n}(s) that returns s repeated {k} times.", [
        T(n, (s,), s * k) for s in ("ab", "", "x")]


def m_first(i):
    k = [1, 2, 3, 4, 5][i]; n = f"first_n_{k}"
    return n, f"Write a function {n}(items) that returns the first {k} elements of items.", [
        T(n, (v,), v[:k]) for v in ([1, 2, 3, 4, 5], [], ["a", "b"])]


def m_last(i):
    k = [1, 2, 3, 4, 5][i]; n = f"last_n_{k}"
    return n, f"Write a function {n}(items) that returns the last {k} elements of items.", [
        T(n, (v,), v[-k:] if v else []) for v in ([1, 2, 3, 4, 5], [], ["a", "b"])]


def m_filter_gt(i):
    k = [0, 2, 5, 10, -1][i]; n = f"filter_gt_{i}"
    return n, f"Write a function {n}(nums) that returns a list of numbers strictly greater than {k}.", [
        T(n, (v,), [x for x in v if x > k]) for v in ([0, 1, 2, 3], [-5, 0, 5], [])]


def m_even_idx(i):
    n = f"sum_even_idx_{i}"
    return n, f"Write a function {n}(nums) that returns the sum of elements at even indices (0, 2, 4, ...).", [
        T(n, (v,), sum(v[::2])) for v in ([1, 2, 3, 4], [], [7])]


def m_multiple(i):
    k = [2, 3, 4, 5, 6][i]; n = f"is_multiple_{k}"
    return n, f"Write a function {n}(x) that returns True if x is divisible by {k}, otherwise False.", [
        T(n, (v,), v % k == 0) for v in (k, k + 1, 0)]


def m_join(i):
    sep = ["-", ",", " ", "|", "_"][i]; n = f"join_with_{i}"
    return n, f"Write a function {n}(words) that joins words into one string using {sep!r} as separator.", [
        T(n, (v,), sep.join(v)) for v in (["a", "b", "c"], [], ["x"])]


def m_count_words(i):
    n = f"count_words_{i}"
    return n, f"Write a function {n}(s) that returns the number of whitespace-separated words in s.", [
        T(n, (v,), len(v.split())) for v in ("one two three", "", "  a   b  ")]


def m_upper_first(i):
    n = f"upper_first_{i}"
    return n, f"Write a function {n}(s) that returns s with its first letter uppercase and the rest unchanged.", [
        T(n, (v,), v[:1].upper() + v[1:]) for v in ("hello", "", "aBC")]


def m_strip_char(i):
    c = "-_#*~"[i]; n = f"strip_char_{i}"
    return n, f"Write a function {n}(s) that removes all leading and trailing {c!r} characters from s.", [
        T(n, (v,), v.strip(c)) for v in (f"{c}abc{c}", c * 3, "abc")]


def m_unique_sorted(i):
    n = f"unique_sorted_{i}"
    return n, f"Write a function {n}(items) that returns the sorted list of distinct elements in items.", [
        T(n, (v,), sorted(set(v))) for v in ([3, 1, 2, 1], [], ["b", "a", "b"])]


def m_count_true(i):
    n = f"count_truthy_{i}"
    return n, f"Write a function {n}(items) that returns how many elements of items are truthy.", [
        T(n, (v,), sum(1 for x in v if x)) for v in ([0, 1, "", "x"], [], [None, True])]


def m_dict_sum(i):
    n = f"dict_sum_{i}"
    return n, f"Write a function {n}(d) that returns the sum of all values in dictionary d.", [
        T(n, (v,), sum(v.values())) for v in ({"a": 1, "b": 2}, {}, {"x": -5, "y": 5})]


def m_dict_keys_gt(i):
    k = [0, 1, 2, 3, 5][i]; n = f"keys_above_{i}"
    return n, f"Write a function {n}(d) that returns the sorted list of keys whose value is greater than {k}.", [
        T(n, (v,), sorted(key for key, val in v.items() if val > k))
        for v in ({"a": 1, "b": 5}, {}, {"z": 0, "y": 10})]


def m_sorted_desc(i):
    n = f"sorted_desc_{i}"
    return n, f"Write a function {n}(nums) that returns nums sorted from largest to smallest.", [
        T(n, (v,), sorted(v, reverse=True)) for v in ([3, 1, 2], [], [-1, -5, 0])]


def m_second_min(i):
    n = f"second_min_{i}"
    return n, f"Write a function {n}(nums) that returns the second smallest distinct number, or None if it does not exist.", [
        T(n, (v,), (sorted(set(v))[1] if len(set(v)) > 1 else None))
        for v in ([3, 1, 2, 1], [1, 1], [])]


def m_diff_count(i):
    n = f"diff_count_{i}"
    return n, f"Write a function {n}(a, b) that returns how many distinct values are in a but not in b.", [
        T(n, (a, b), len(set(a) - set(b)))
        for a, b in (([1, 2, 3], [2]), ([], [1]), (["x", "y"], ["x"]))]


def m_product(i):
    n = f"product_{i}"
    def prod(v):
        r = 1
        for x in v:
            r *= x
        return r
    return n, f"Write a function {n}(nums) that returns the product of all numbers in nums. The product of an empty list is 1.", [
        T(n, (v,), prod(v)) for v in ([2, 3, 4], [], [0, 5])]


def m_digit_count(i):
    n = f"digit_count_{i}"
    return n, f"Write a function {n}(x) that returns the number of decimal digits of integer x, ignoring a minus sign.", [
        T(n, (v,), len(str(abs(v)))) for v in (12345, 0, -987)]


def m_pal_num(i):
    n = f"pal_number_{i}"
    return n, f"Write a function {n}(x) that returns True if the decimal digits of x form a palindrome, ignoring a minus sign.", [
        T(n, (v,), str(abs(v)) == str(abs(v))[::-1]) for v in (121, 123, 7)]


def m_gcd(i):
    n = f"gcd_{i}"
    def g(a, b):
        while b:
            a, b = b, a % b
        return a
    return n, f"Write a function {n}(a, b) that returns the greatest common divisor of two positive integers.", [
        T(n, (a, b), g(a, b)) for a, b in ((12, 8), (7, 3), (100, 25))]


def m_fib(i):
    n = f"fib_{i}"
    def f(k):
        a, b = 0, 1
        for _ in range(k):
            a, b = b, a + b
        return a
    return n, f"Write a function {n}(k) that returns the k-th Fibonacci number, with {n}(0) = 0 and {n}(1) = 1.", [
        T(n, (v,), f(v)) for v in (0, 1, 8)]


def m_factorial(i):
    n = f"factorial_{i}"
    def fac(k):
        r = 1
        for x in range(2, k + 1):
            r *= x
        return r
    return n, f"Write a function {n}(k) that returns k factorial. {n}(0) is 1.", [
        T(n, (v,), fac(v)) for v in (0, 1, 5)]


BUILDERS = [
    m_add, m_mul, m_sum_to, m_count_char, m_remove_char, m_repeat,
    m_first, m_last, m_filter_gt, m_even_idx, m_multiple, m_join,
    m_count_words, m_upper_first, m_strip_char, m_unique_sorted,
    m_count_true, m_dict_sum, m_dict_keys_gt, m_sorted_desc,
    m_second_min, m_diff_count, m_product, m_digit_count,
    m_pal_num, m_gcd, m_fib, m_factorial,
]


def main():
    tasks = [json.loads(line) for line in OUT.read_text(encoding="utf-8").splitlines() if line.strip()]
    next_id = max(t["id"] for t in tasks) + 1
    for b in BUILDERS:
        for i in range(5):
            name, prompt, tests = b(i)
            tasks.append({"id": next_id, "prompt": prompt, "tests": tests})
            next_id += 1
    OUT.write_text("\n".join(json.dumps(t, ensure_ascii=False) for t in tasks) + "\n", encoding="utf-8")
    print(f"wrote {len(tasks)} tasks to {OUT}")


if __name__ == "__main__":
    main()
