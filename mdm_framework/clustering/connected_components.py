class ConnectedComponents:
    """
    Alternative lightweight clustering logic
    Useful for small/medium datasets or debugging
    """

    def run(self, edges):

        parent = {}

        def find(x):
            while parent.get(x, x) != x:
                x = parent[x]
            return x

        def union(x, y):
            parent[find(x)] = find(y)

        rows = edges.collect()

        for r in rows:
            union(r["src"], r["dst"])

        return [(k, find(k)) for k in parent.keys()]