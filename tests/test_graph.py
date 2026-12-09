from data_structures.graph import Graph


def test_direct_edge():
    g = Graph()
    g.add_edge(1, 2)
    assert g.has_path(1, 2) is True


def test_edges_are_directed():
    g = Graph()
    g.add_edge(1, 2)
    assert g.has_path(2, 1) is False


def test_multi_hop_path():
    g = Graph()
    g.add_edge(1, 2)
    g.add_edge(2, 3)
    g.add_edge(3, 4)
    assert g.has_path(1, 4) is True


def test_unknown_vertices():
    g = Graph()
    g.add_edge(1, 2)
    assert g.has_path(1, 99) is False
    assert g.has_path(99, 1) is False


def test_vertex_reaches_itself():
    g = Graph()
    g.add_edge(1, 2)
    assert g.has_path(1, 1) is True
    assert g.has_path(2, 2) is True


def test_cycle_does_not_loop_forever():
    g = Graph()
    g.add_edge(1, 2)
    g.add_edge(2, 3)
    g.add_edge(3, 1)
    assert g.has_path(1, 3) is True
    assert g.has_path(1, 4) is False


def test_remove_edge():
    g = Graph()
    g.add_edge(1, 2)
    g.add_edge(2, 3)
    assert g.remove_edge(2, 3) is True
    assert g.has_path(1, 3) is False
    assert g.remove_edge(2, 3) is False
    assert g.remove_edge(7, 8) is False


def test_duplicate_edges():
    g = Graph()
    g.add_edge(1, 2)
    g.add_edge(1, 2)
    assert g.remove_edge(1, 2) is True
    assert g.has_path(1, 2) is False
