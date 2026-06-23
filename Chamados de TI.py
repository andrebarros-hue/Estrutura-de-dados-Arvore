class Node:
    def __init__(self, ticket_id, title):
        self.ticket_id = ticket_id
        self.title = title
        self.left = None
        self.right = None


class Tree:
    def __init__(self):
        self.root = None

    def add(self, ticket_id, title, root=None):

        if self.root is None:
            self.root = Node(ticket_id, title)
            return

        if root is None:
            root = self.root

        if ticket_id < root.ticket_id:

            if root.left is None:
                root.left = Node(ticket_id, title)
            else:
                self.add(ticket_id, title, root.left)

        else:

            if root.right is None:
                root.right = Node(ticket_id, title)
            else:
                self.add(ticket_id, title, root.right)

    def print_in_order(self, root=None):

        if root is None:
            root = self.root

        if root:

            if root.left:
                self.print_in_order(root.left)

            print(f"Chamado #{root.ticket_id} - {root.title}")

            if root.right:
                self.print_in_order(root.right)

    def print_pre_order(self, root=None):

        if root is None:
            root = self.root

        if root:

            print(f"Chamado #{root.ticket_id} - {root.title}")

            if root.left:
                self.print_pre_order(root.left)

            if root.right:
                self.print_pre_order(root.right)

    def print_post_order(self, root=None):

        if root is None:
            root = self.root

        if root:

            if root.left:
                self.print_post_order(root.left)

            if root.right:
                self.print_post_order(root.right)

            print(f"Chamado #{root.ticket_id} - {root.title}")


tree = Tree()

tree.add(105, "Computador nao liga")
tree.add(210, "Erro no sistema")
tree.add(115, "Troca de teclado")
tree.add(320, "Instalacao de impressora")
tree.add(150, "Internet lenta")
tree.add(90, "Reset de senha")

print("=== EM ORDEM ===")
tree.print_in_order()

print("\n=== PRE ORDEM ===")
tree.print_pre_order()

print("\n=== POS ORDEM ===")
tree.print_post_order()