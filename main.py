import yaml

class Node:
    def __init__(self, value):
        # Each node stores a value and two references
        self.value = value
        self.left = None
        self.right = None


# TREE OPERATIONS 

def add_node_by_path(root, path, value):
    """
    Adds a node using a path string.
    Example: "LLR" means left -> left -> right
    """
    current = root

    # Traverse until the second last node
    for direction in path[:-1]:
        if direction == "L":
            if current.left is None:
                # Create an empty node if path does not exist
                current.left = Node(None)
            current = current.left

        elif direction == "R":
            if current.right is None:
                current.right = Node(None)
            current = current.right

    # Add the new node at the final direction
    if path[-1] == "L":
        current.left = Node(value)
    elif path[-1] == "R":
        current.right = Node(value)


def edit_node_by_path(root, path, value):
    """
    Changes the value of an existing node
    """
    current = root
    for direction in path:
        if current is None:
            return
        current = current.left if direction == "L" else current.right
    current.value = value


def delete_tree(root):
    """
    Deletes the entire tree.
    Python garbage collection handles memory cleanup.
    """
    return None


def print_tree(root, level=0, prefix="Root:"):
    """
    Prints the tree in a readable hierarchical format
    """
    if root is not None:
        print(" " * (level * 4) + prefix + str(root.value))
        print_tree(root.left, level + 1, "L---")
        print_tree(root.right, level + 1, "R---")


#  YAML FUNCTIONS 

def tree_to_dict(root):
    """
    Converts tree structure into dictionary
    so that it can be written to YAML
    """
    if root is None:
        return None

    return {
        "value": root.value,
        "left": tree_to_dict(root.left),
        "right": tree_to_dict(root.right)
    }


def dict_to_tree(data):
    """
    Builds tree back from dictionary data
    """
    if data is None:
        return None

    node = Node(data["value"])
    node.left = dict_to_tree(data.get("left"))
    node.right = dict_to_tree(data.get("right"))
    return node


def write_tree_to_yaml(root, filename):
    """
    Writes tree data into a YAML file
    """
    with open(filename, "w") as file:
        yaml.dump(tree_to_dict(root), file)


def build_tree_from_yaml(filename):
    """
    Reads YAML file and reconstructs the tree
    """
    with open(filename, "r") as file:
        data = yaml.safe_load(file)
    return dict_to_tree(data)


# BONUS FEATURE: GENERAL TREE (ANY NUMBER OF CHILDREN)


class GeneralNode:
    def __init__(self, value):
        """
        General tree node where each node can have
        any number of children
        """
        self.value = value
        self.children = []


def add_child(parent, value):
    """
    Adds a new child node to the given parent node
    """
    child = GeneralNode(value)
    parent.children.append(child)
    return child


def print_general_tree(root, level=0):
    """
    Prints the general tree structure recursively
    """
    if root is None:
        return

    print(" " * (level * 4) + str(root.value))

    for child in root.children:
        print_general_tree(child, level + 1)


# ---------- YAML FUNCTIONS FOR GENERAL TREE ----------

def general_tree_to_dict(root):
    """
    Converts a general tree into dictionary format
    for YAML serialization
    """
    if root is None:
        return None

    return {
        "value": root.value,
        "children": [general_tree_to_dict(child) for child in root.children]
    }


def dict_to_general_tree(data):
    """
    Builds a general tree back from YAML dictionary
    """
    if data is None:
        return None

    node = GeneralNode(data["value"])
    for child_data in data.get("children", []):
        node.children.append(dict_to_general_tree(child_data))

    return node


def write_general_tree_to_yaml(root, filename):
    """
    Writes general tree structure into YAML file
    """
    with open(filename, "w") as file:
        yaml.dump(general_tree_to_dict(root), file)


def build_general_tree_from_yaml(filename):
    """
    Reads YAML file and reconstructs general tree
    """
    with open(filename, "r") as file:
        data = yaml.safe_load(file)
    return dict_to_general_tree(data)
