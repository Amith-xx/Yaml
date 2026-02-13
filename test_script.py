from main import *

if __name__ == "__main__":
    # Creating root node
    root = Node(10)

    # Adding nodes using path notation
    add_node_by_path(root, "L", 5)
    add_node_by_path(root, "R", 15)
    add_node_by_path(root, "LL", 3)
    add_node_by_path(root, "LR", 7)
    add_node_by_path(root, "RR", 18)

    print("Tree after adding nodes:")
    print_tree(root)

    # Writing tree to YAML
    write_tree_to_yaml(root, "output.yaml")

    print("\nTree reconstructed from YAML:")
    new_root = build_tree_from_yaml("output.yaml")
    print_tree(new_root)
