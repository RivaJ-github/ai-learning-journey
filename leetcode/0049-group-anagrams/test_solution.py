from solution import Solution


def normalize(groups: list[list[str]]) -> list[list[str]]:
    return sorted([sorted(g) for g in groups])


def test_example_1():
    assert normalize(Solution().groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == [
        ["ate", "eat", "tea"],
        ["bat"],
        ["nat", "tan"],
    ]


def test_single_empty_string():
    assert Solution().groupAnagrams([""]) == [[""]]


def test_single_character():
    assert Solution().groupAnagrams(["a"]) == [["a"]]


def test_empty_input():
    assert Solution().groupAnagrams([]) == []


def test_no_anagrams():
    assert normalize(Solution().groupAnagrams(["abc", "def", "ghi"])) == [
        ["abc"],
        ["def"],
        ["ghi"],
    ]


def test_duplicate_words():
    assert normalize(Solution().groupAnagrams(["a", "a"])) == [["a", "a"]]


def test_mixed_lengths():
    assert normalize(Solution().groupAnagrams(["ab", "ba", "a"])) == [
        ["a"],
        ["ab", "ba"],
    ]
