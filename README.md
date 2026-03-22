# AVL Tree with Finger Search Optimization

A robust Python 3.13 implementation of an **AVL Tree** (Self-Balancing Binary Search Tree) featuring **Finger Search** and **Finger Insert** optimizations. This project was developed as part of the Data Structures course at Tel Aviv University.

## 📌 Project Overview
The project implements a dictionary data structure based on an AVL tree. Beyond standard operations, it focuses on optimizing performance for nearly-sorted data by utilizing a "Finger" (a pointer to the maximum node) to accelerate search and insertion operations.

### Key Features
- **Self-Balancing:** Maintains $O(\log n)$ height using standard AVL rotations (Left, Right, LR, RL).
- **Finger Search & Insert:** Starts searching from the maximum node, achieving $O(d)$ time where $d$ is the distance in the tree from the finger, leading to $O(1)$ amortized cost for sorted input.
- **Advanced Operations:** - `join(t1, k, v, t2)`: Joins two AVL trees in $O(\Delta h + 1)$ time.
  - `split(x)`: Splits a tree into two based on a node in $O(\log n)$ time.
- **Robust Architecture:** Uses virtual nodes (External Leaves) for clean boundary handling.

## 📊 Experimental Analysis
The project includes a comprehensive study of **Insertion Sort** using this AVL implementation. We analyzed the relationship between the number of inversions ($I$) in the input and the total search cost.

### Performance Summary
Based on tests with up to 307,200 elements:
- **Sorted Input:** Search cost is $O(n)$ due to finger optimization.
- **Random/Reverse Input:** Search cost follows $O(n \log n)$.
- **Mathematical Proof:** The empirical results validate the theoretical bound of $O(n \cdot \log(\frac{I}{n} + 2))$.

## 💻 Implementation Details
- **`AVLNode`**: Stores `key`, `value`, `height`, `pointers`, and handles rebalancing metadata.
- **`AVLTree`**: The main class managing the tree root, size, and the `_max_node` pointer for finger operations.

## 🚀 Getting Started
### Prerequisites
- Python 3.13 or higher.

### Usage
```python
from AVLTree import AVLTree

# Initialize tree
tree = AVLTree()

# Optimized insertion
tree.insert(10, "Data1")
tree.insert(20, "Data2")

# Search
node = tree.search(10)
if node:
    print(f"Found: {node.get_value()}")
