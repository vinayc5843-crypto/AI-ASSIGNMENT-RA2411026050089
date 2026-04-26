# Map Coloring CSP Solver

class MapColoringCSP:
    def __init__(self, neighbors, colors):
        self.neighbors = neighbors
        self.colors = colors
        self.assignment = {}

    def solve(self, regions):
        if len(self.assignment) == len(regions): return self.assignment
        unassigned = [r for r in regions if r not in self.assignment]
        region = unassigned[0]
        for color in self.colors:
            if self.is_safe(region, color):
                self.assignment[region] = color
                if self.solve(regions): return self.assignment
                del self.assignment[region]
        return None

    def is_safe(self, region, color):
        for n in self.neighbors.get(region, []):
            if n in self.assignment and self.assignment[n] == color: return False
        return True

if __name__ == "__main__":
    regions = ['A', 'B', 'C', 'D']
    neighbors = {'A': ['B', 'C'], 'B': ['A', 'C', 'D'], 'C': ['A', 'B', 'D'], 'D': ['B', 'C']}
    csp = MapColoringCSP(neighbors, ['Red', 'Green', 'Blue'])
    print(f"Solution: {csp.solve(regions)}")
