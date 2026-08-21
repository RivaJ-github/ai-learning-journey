from solution import Solution


def test_example_1():
    assert Solution().isPalindrome("A man, a plan, a canal: Panama") is True


def test_example_2():
    assert Solution().isPalindrome("race a car") is False


def test_empty_or_spaces_only():
    assert Solution().isPalindrome(" ") is True
    assert Solution().isPalindrome("") is True
    assert Solution().isPalindrome("   ") is True


def test_single_char():
    assert Solution().isPalindrome("a") is True


def test_all_same_char():
    assert Solution().isPalindrome("aaaa") is True


def test_odd_length_palindrome():
    assert Solution().isPalindrome("aba") is True


def test_even_length_palindrome():
    assert Solution().isPalindrome("abba") is True


def test_mixed_case():
    assert Solution().isPalindrome("RaCeCaR") is True


def test_with_numbers():
    assert Solution().isPalindrome("a1b2b1a") is True


def test_not_palindrome():
    assert Solution().isPalindrome("hello") is False


def test_palindrome_with_punctuation():
    assert Solution().isPalindrome("0P") is False
    assert Solution().isPalindrome(".,.,.,.") is True