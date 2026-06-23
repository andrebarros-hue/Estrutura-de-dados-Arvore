from typing import Optional

class Node:
    def __init__(self, priority: int, process: str):
        self.priority = priority
        self.process = process
        self.left: Optional['Node'] = None
        self.right: Optional['Node'] = None


class ProcessTree:
    def __init__(self):
        self.root: Optional[Node] = None

    def add(self, priority: int, process: str) -> None:
        self.root = self._add(self.root, priority, process)

    def _add(self, node: Optional[Node], priority: int, process: str) -> Node:
        if node is None:
            return Node(priority, process)
        
        if priority < node.priority:
            node.left = self._add(node.left, priority, process)
        else:
            node.right = self._add(node.right, priority, process)
        return node

    def search(self, priority: int) -> Optional[Node]:
        return self._search(self.root, priority)

    def _search(self, node: Optional[Node], priority: int) -> Optional[Node]:
        if node is None or node.priority == priority:
            return node
        
        if priority < node.priority:
            return self._search(node.left, priority)
        return self._search(node.right, priority)

    def print_in_order(self, node: Optional[Node] = None, first_call: bool = True) -> None:
        if first_call:
            node = self.root
            
        if node:
            self.print_in_order(node.left, False)
            print(f"Prioridade {node.priority}: {node.process}")
            self.print_in_order(node.right, False)

    def print_pre_order(self, node: Optional[Node] = None, first_call: bool = True) -> None:
        if first_call:
            node = self.root
            
        if node:
            print(f"Prioridade {node.priority}: {node.process}")
            self.print_pre_order(node.left, False)
            self.print_pre_order(node.right, False)

    def print_post_order(self, node: Optional[Node] = None, first_call: bool = True) -> None:
        if first_call:
            node = self.root
            
        if node:
            self.print_post_order(node.left, False)
            self.print_post_order(node.right, False)
            print(f"Prioridade {node.priority}: {node.process}")


if __name__ == "__main__":
    tree = ProcessTree()

    processos = [
        (50, "Google Chrome"), (20, "Spotify"), (80, "Visual Studio Code"),
        (10, "Antivirus"), (35, "Discord"), (70, "Docker"), (90, "Banco de Dados")
    ]
    for prio, name in processos:
        tree.add(prio, name)

    print("--- EM ORDEM ---")
    tree.print_in_order()

    print("\n--- PRÉ-ORDEM ---")
    tree.print_pre_order()

    print("\n--- PÓS-ORDEM ---")
    tree.print_post_order()

    print("\n--- BUSCA ---")
    resultado = tree.search(70)
    if resultado:
        print(f"Encontrado: {resultado.process}")
    else:
        print("Processo não encontrado.")