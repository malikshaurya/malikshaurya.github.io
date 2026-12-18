from sorting import bubble_sort

def test_small_list():
    assert bubble_sort([3, 1, 2]) == [1, 2, 3]

def test_empty_list():
    assert bubble_sort([]) == []

def test_matches_python():
    data = [8, 3, 5, 1, 9, 2]
    assert bubble_sort(data) == sorted(data)