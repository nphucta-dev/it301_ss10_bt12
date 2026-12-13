import pytest
from time import perf_counter
from xem_gan_day import RecentlyViewed


def make(limit, *codes):
    h = RecentlyViewed(limit)
    for code in codes:
        h.view(code)
    return h


def test_capacity():
    assert make(3, 'SP01', 'sp02', ' SP03 ', 'SP04').items() == ['SP04', 'SP03', 'SP02']


def test_repeat():
    assert make(3, 'A', 'B', 'C', 'A').items() == ['A', 'C', 'B']


def test_normalize():
    assert make(3, 'sp01', ' SP01 ', '', ' ').items() == ['SP01']


def test_limit_one():
    assert make(1, 'A', 'B', 'B').items() == ['B']


def test_resize():
    h = make(4, 'A', 'B', 'C', 'D')
    h.set_limit(2)
    assert h.items() == ['D', 'C']
    h.set_limit(3)
    h.view('E')
    assert h.items() == ['E', 'D', 'C']


def test_invalid():
    h = make(3, 'A')
    for value in (0, -1, 2.5, '3', True):
        with pytest.raises(ValueError, match='^Giới hạn phải là số nguyên dương$'):
            RecentlyViewed(value)
        with pytest.raises(ValueError, match='^Giới hạn phải là số nguyên dương$'):
            h.set_limit(value)
        assert h.items() == ['A']
    h.view('B')
    h.view('C')
    assert h.items() == ['C', 'B', 'A']


def test_clear():
    h = make(2, 'A', 'B')
    h.clear()
    assert h.items() == []
    for code in ('C', 'D', 'E'):
        h.view(code)
    assert h.items() == ['E', 'D']


def test_performance():
    h = RecentlyViewed(20)
    start = perf_counter()
    for i in range(200000):
        h.view(f'SP{i % 31:02}')
    assert perf_counter() - start < 2
    assert h.items() == [f'SP{i % 31:02}' for i in range(199999, 199979, -1)]
