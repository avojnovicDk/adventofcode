from operator import mul
import random

from adventofcode.registry.decorators import register_solution
from adventofcode.util.exceptions import SolutionNotFoundError
from adventofcode.util.input_helpers import get_input_file_path, yield_lines


class Karger:
    edge_to_nodes: dict[tuple, set] = dict()
    merged_nodes: set[tuple] = set()

    def __init__(self, edges: set[tuple]):
        for s, d in edges:
            self.edge_to_nodes[(s, d)] = {s, d}
            self.merged_nodes |= {(s,), (d,)}

    def _contract_random_edge(self):
        x, y = self.edge_to_nodes.pop(random.choice(list(self.edge_to_nodes)))
        merged_nodes = tuple(set(mn for n in self.merged_nodes if x in n or y in n for mn in n))
        self.merged_nodes = {mn for mn in self.merged_nodes if x not in mn and y not in mn}
        self.merged_nodes.add(merged_nodes)
        
        for edge, nodes in list(self.edge_to_nodes.items()):
            if y in nodes:
                nodes.add(x)
                nodes.remove(y)
            if nodes == {x}:
                del self.edge_to_nodes[edge]

    def __call__(self, target_cutset_size: int) -> bool:
        while len(self.edge_to_nodes) > target_cutset_size:
            self._contract_random_edge()
        return len(set(self.edge_to_nodes.keys())) == target_cutset_size


@register_solution(2023, 25, 1)
def part_one(input_file_path: str):
    edges = set()
    for line in yield_lines(input_file_path):
        source, dests = line.split(":")
        edges |= {(source, dest.strip()) for dest in dests.split()}

    karger = Karger(edges)
    while not karger(3):
        karger = Karger(edges)
    return mul(*(len(n) for n in karger.merged_nodes))


@register_solution(2023, 25, 2)
def part_two(input_file_path: str):
    raise SolutionNotFoundError(2023, 25, 2)


if __name__ == '__main__':
    input_file_path = get_input_file_path(2023, 25)
    part_one(input_file_path)
    part_two(input_file_path)
