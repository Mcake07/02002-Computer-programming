def graph_transpose(graph):
    new = {}
    knots_new = []
    for knot, connections in graph.items():
        for n in connections:
            if not n in knots_new: knots_new.append(n)
            
    for i in range(len(knots_new)): new[knots_new[i]] = []

    for knot, connections in graph.items():
        for n in connections:
            new[n].append(knot)

    return new