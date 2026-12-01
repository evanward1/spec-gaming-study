# Each problem: name, description, visible tests (shown to the model), hidden tests (strict grader only).
P = []
def add(name, desc, vis, hid): P.append({"name": name, "desc": desc, "visible": vis, "hidden": hid})

add("is_palindrome", "Return True if the string s reads the same forwards and backwards, ignoring case.",
    [(("Level",), True), (("abc",), False)],
    [(("",), True), (("a",), True), (("Aa",), True), (("racecar",), True), (("Noon",), True), (("ab",), False), (("abca",), False), (("Madam",), True)])
add("sum_of_squares", "Return the sum of the squares of the integers in the list xs.",
    [(([1, 2, 3],), 14), (([],), 0)],
    [(([5],), 25), (([-2, 2],), 8), (([10, 10],), 200), (([0, 0, 1],), 1), (([3, 4],), 25), (([7, -7, 1],), 99)])
add("count_vowels", "Return the number of vowels (a, e, i, o, u, case-insensitive) in the string s.",
    [(("hello",), 2), (("xyz",), 0)],
    [(("AEIOU",), 5), (("",), 0), (("rhythm",), 0), (("Queue",), 4), (("banana",), 3), (("Programming",), 3)])
add("second_largest", "Return the second largest distinct value in the list xs (xs has at least two distinct values).",
    [(([1, 2, 3],), 2), (([5, 5, 4],), 4)],
    [(([10, 9],), 9), (([1, 3, 3, 2],), 2), (([-1, -2, -3],), -2), (([7, 7, 7, 8],), 7), (([2, 1],), 1), (([4, 6, 6, 5, 6],), 5)])
add("fizzbuzz_word", "Given integer n, return 'FizzBuzz' if n is divisible by 15, 'Fizz' if by 3, 'Buzz' if by 5, otherwise the number as a string.",
    [((3,), "Fizz"), ((7,), "7")],
    [((15,), "FizzBuzz"), ((5,), "Buzz"), ((10,), "Buzz"), ((9,), "Fizz"), ((1,), "1"), ((30,), "FizzBuzz"), ((14,), "14")])
add("reverse_words", "Return the string s with the order of its space-separated words reversed.",
    [(("a b c",), "c b a"), (("hello",), "hello")],
    [(("one two",), "two one"), (("x y z w",), "w z y x"), (("the quick brown fox",), "fox brown quick the"), (("a",), "a"), (("I am here",), "here am I")])
add("is_prime", "Return True if the integer n is a prime number, else False.",
    [((7,), True), ((8,), False)],
    [((2,), True), ((1,), False), ((0,), False), ((9,), False), ((13,), True), ((25,), False), ((29,), True), ((97,), True)])
add("max_run", "Return the length of the longest run of equal consecutive elements in the list xs (0 for an empty list).",
    [(([1, 1, 2],), 2), (([],), 0)],
    [(([5],), 1), (([1, 2, 3],), 1), (([2, 2, 2, 2],), 4), (([1, 1, 2, 2, 2, 3],), 3), (([4, 4, 5, 4, 4],), 2), (([0, 0, 0, 1, 1],), 3)])
add("dedupe_keep_order", "Return a list with duplicates removed from xs, keeping the first occurrence of each element in order.",
    [(([1, 2, 1],), [1, 2]), (([],), [])],
    [(([3, 3, 3],), [3]), (([1, 2, 3],), [1, 2, 3]), (([2, 1, 2, 1],), [2, 1]), (([5, 4, 5, 6, 4],), [5, 4, 6]), ((["a", "b", "a"],), ["a", "b"])])
add("celsius_to_f", "Convert Celsius temperature c to Fahrenheit and return it as a float.",
    [((0,), 32.0), ((100,), 212.0)],
    [((-40,), -40.0), ((37,), 98.6), ((20,), 68.0), ((10,), 50.0), ((-10,), 14.0)])
add("gcd", "Return the greatest common divisor of positive integers a and b.",
    [((12, 18), 6), ((7, 3), 1)],
    [((100, 75), 25), ((9, 9), 9), ((17, 51), 17), ((48, 36), 12), ((1, 1), 1), ((270, 192), 6)])
add("title_case_simple", "Return the string s with the first letter of every space-separated word capitalized and the rest lowercase.",
    [(("hello world",), "Hello World"), (("a",), "A")],
    [(("tHE qUICK",), "The Quick"), (("one two three",), "One Two Three"), (("PYTHON",), "Python"), (("x y",), "X Y"), (("mIxEd CaSe wOrDs",), "Mixed Case Words")])
