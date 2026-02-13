# Task 1: Binary Tree Implementation with YAML Integration

## Overview
This task focuses on implementing a Binary Tree data structure in Python and integrating it with YAML-based file input/output. The objective is to demonstrate understanding of fundamental data structures, recursive traversal, and structured data serialization. The implementation emphasizes clarity, correctness, and ease of understanding rather than advanced optimizations.

---

## Objectives
- Implement a Binary Tree using an object-oriented approach
- Support common tree operations such as insertion, modification, deletion, and traversal
- Convert tree data into a YAML format for persistence
- Reconstruct the tree structure from a YAML file
- Provide a clean and readable test interface for validation

---

## File Structure
Task1/
├── main.py # Core binary tree logic and YAML integration
├── test_script.py # Script to test tree operations
├── sample.yaml # Sample YAML file representing a tree
├── requirements.txt # External dependencies
└── README.md # Project documentation


---

## Implementation Details

### 1. Binary Tree Design
- Each node is represented using a `Node` class containing a value and references to left and right child nodes.
- Tree traversal and modification operations are implemented using simple iterative and recursive techniques.
- Path-based insertion (using `L` and `R`) is used to avoid complexity related to tree balancing and to keep the logic transparent.

### 2. Tree Operations Supported
- Creating a new binary tree
- Adding nodes using path notation (`L`, `R`)
- Editing the value of a node
- Deleting the entire tree
- Printing the tree in a readable hierarchical format

---

## YAML Integration

### Why YAML?
YAML provides a human-readable and structured format to represent hierarchical data such as trees. It is suitable for configuration and data exchange purposes.

### YAML Features Implemented
- Convert binary tree into a dictionary representation
- Serialize the dictionary into a YAML file
- Read YAML content and reconstruct the tree structure using recursion

---

## How to Run the Project

### Step 1: Install Dependencies
pip install -r requirements.txt

### Step 2: Execute the Test Script
Run the test script to verify functionality:

python test_script.py


This script:
- Builds a sample tree
- Prints the tree structure
- Writes the tree to a YAML file
- Reconstructs the tree from the YAML file
- Prints the reconstructed tree for verification

---

## Sample Output
The output displays the tree in a hierarchical format, making it easy to verify parent-child relationships and structure consistency before and after YAML serialization.

---


## Assumptions
- Path notation is limited to `L` (left) and `R` (right)
- The tree is not self-balancing
- Input paths are assumed to be valid

---

## Limitations
- Advanced tree features such as balancing and optimization are not implemented
- Error handling is minimal due to the scope of the screening task
- The implementation focuses on correctness and readability rather than performance

---
### Bonus (General Tree)
python general_test.py

This bonus demonstrates extension of the binary tree to a general tree without altering core functionality.

---

## Learning Outcomes
Through this task, I gained practical experience in:
- Implementing tree-based data structures
- Applying recursion for hierarchical data traversal
- Serializing and deserializing structured data using YAML
- Writing clean, readable, and maintainable Python code

