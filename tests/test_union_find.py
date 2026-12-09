from data_structures.union_find import UnionFind


def test_initially_all_separate():
    uf = UnionFind(5)
    assert uf.get_num_components() == 5
    for i in range(5):
        assert uf.find(i) == i
    assert uf.is_same_component(0, 1) is False


def test_union_merges():
    uf = UnionFind(5)
    assert uf.union(0, 1) is True
    assert uf.is_same_component(0, 1) is True
    assert uf.get_num_components() == 4


def test_union_same_component_returns_false():
    uf = UnionFind(3)
    uf.union(0, 1)
    assert uf.union(1, 0) is False
    assert uf.get_num_components() == 2


def test_transitive():
    uf = UnionFind(4)
    uf.union(0, 1)
    uf.union(1, 2)
    assert uf.is_same_component(0, 2) is True
    assert uf.is_same_component(0, 3) is False
    assert uf.find(0) == uf.find(2)


def test_merge_two_groups():
    uf = UnionFind(6)
    uf.union(0, 1)
    uf.union(2, 3)
    uf.union(4, 5)
    assert uf.get_num_components() == 3
    uf.union(1, 3)
    assert uf.is_same_component(0, 2) is True
    assert uf.get_num_components() == 2


def test_long_chain_is_fast():
    n = 100_000
    uf = UnionFind(n)
    for i in range(n - 1):
        uf.union(i, i + 1)
    assert uf.get_num_components() == 1
    assert uf.is_same_component(0, n - 1) is True
