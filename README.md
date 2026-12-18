# AVL Tree Insertion

Python implementation of insertion in an AVL tree. 
After each insert, the tree checks whether it became unbalanced and fixes it with rotations.

## Flow Diagram

```mermaid
flowchart TD
    A([Start: insert key]) --> B[Insert key like a normal BST]
    B --> C[Update height of the current node]
    C --> D[Balance factor = height of left - height of right]
    D --> E{Balance factor > 1?}
    E -- Yes --> F{key < left child key?}
    F -- Yes --> G[LL case: right rotation]
    F -- No --> H[LR case: left rotate left child, then right rotate node]
    E -- No --> I{Balance factor < -1?}
    I -- Yes --> J{key > right child key?}
    J -- Yes --> K[RR case: left rotation]
    J -- No --> L[RL case: right rotate right child, then left rotate node]
    I -- No --> M[Node is balanced: no rotation]
    G --> N([Return new subtree root])
    H --> N
    K --> N
    L --> N
    M --> N
```

## Output

Run `avl_tree.py` to see this:

```
Inserted 10 -> preorder: [10]
Inserted 20 -> preorder: [10, 20]
Inserted 30 -> preorder: [20, 10, 30]
Inserted 40 -> preorder: [20, 10, 30, 40]
Inserted 50 -> preorder: [20, 10, 40, 30, 50]
Inserted 25 -> preorder: [30, 20, 10, 25, 40, 50]
Inorder (sorted): [10, 20, 25, 30, 40, 50]
Root balance factor: 0
```

## Code
'see avl-tree.py'
