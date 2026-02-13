from main import *

if __name__ == "__main__":
    root = GeneralNode(1)

    child1 = add_child(root, 2)
    child2 = add_child(root, 3)

    add_child(child1, 4)
    add_child(child1, 5)
    add_child(child2, 6)

    print("General Tree Structure:")
    print_general_tree(root)

    write_general_tree_to_yaml(root, "general_output.yaml")

    print("\nGeneral Tree rebuilt from YAML:")
    new_root = build_general_tree_from_yaml("general_output.yaml")
    print_general_tree(new_root)
