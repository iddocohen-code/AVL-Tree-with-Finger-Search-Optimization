# id1: 206894032
# name1: Netanel Bar On
# username1: netanelbaron
# id2: 318720117
# name2: Iddo Cohen
# username2: iddocohen


"""A class represnting a node in an AVL tree"""


class AVLNode(object):
    """Constructor, you are allowed to add more fields.

    @type key: int
    @param key: key of your node
    @type value: string
    @param value: data of your node
    """

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = None
        if (key == None) and (value == None):  # if its not a real node the height is -1
            self.height = -1
        else:  # if its a real node the height is 0
            self.height = 0

    """returns whether self is not a virtual node 

	@rtype: bool
	@returns: False if self is a virtual node, True otherwise.
	"""

    def is_real_node(self):
        return self.height != -1


"""
A class implementing an AVL tree.
"""


class AVLTree(object):
    """
    Constructor, you are allowed to add more fields.
    """

    def __init__(self):
        self.root = None
        self._size = 0
        self._max_node = None

    # Helper functions:

    def _search_from_node(self, node, key, accumulated_cost):
        """
        Helper function: searches downwards starting from 'node'.
        Time Complexity: O(log n), because the loop traverses the height of the tree, which is logarithmic in AVL.
        """
        current = node
        cost = accumulated_cost

        while current.is_real_node():
            if key == current.key:
                return current, cost + 1
            elif key < current.key:
                current = current.left
            else:
                current = current.right
            cost += 1
        return None, cost + 1

    def _update_height(self, node):
        """Helper: updates the height of a node"""
        node.height = max(self._get_height(node.left), self._get_height(node.right)) + 1

    def _get_height(self, node):
        """Helper: Returns height of node, or -1 if node is virtual/None"""
        if not node or not node.is_real_node():
            return -1
        return node.height

    def _get_balance_factor(self, node):
        """Helper: Returns balance factor (left - right)"""
        return self._get_height(node.left) - self._get_height(node.right)

    def _right_rotate(self, z):
        """
        Helper: Performs a right rotation around z.
        Updates parent pointers and heights.
        Returns the new root of the subtree (y).
        """
        y = z.left
        right_subtree = y.right

        # Perform rotation
        y.right = z
        z.left = right_subtree

        # Update parents
        y.parent = z.parent
        z.parent = y
        right_subtree.parent = z

        # Link y to z's original parent
        if y.parent is None:
            self.root = y
        elif y.parent.left == z:
            y.parent.left = y
        else:
            y.parent.right = y

        # Update heights (z first, then y)
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))

        return y

    def _left_rotate(self, z):
        """
        Helper: Performs a left rotation around z.
        """
        y = z.right
        left_subtree = y.left

        # Perform rotation
        y.left = z
        z.right = left_subtree

        # Update parents
        y.parent = z.parent
        z.parent = y
        left_subtree.parent = z

        # Link y to z's original parent
        if y.parent is None:
            self.root = y
        elif y.parent.left == z:
            y.parent.left = y
        else:
            y.parent.right = y

        # Update heights
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))

        return y

    def _rebalance_after_insert(self, node):
        """
        Helper: rebalance the tree after an insertion.
        It climbs up from the inserted node's parent to the root.
        returns: The number of 'promote' operations (height updates without rotations).
        Time Complexity: O(log n). We traverse up from the inserted node to the root (tree height), performing O(1) operations at each level.
        """
        promotes = 0
        while node is not None:
            old_height = node.height

            # Calculate new height based on children
            new_height = 1 + max(
                self._get_height(node.left), self._get_height(node.right)
            )
            bf = self._get_balance_factor(node)

            # Check for imbalance (|BF| >= 2)
            if abs(bf) >= 2:
                # Determine rotation type
                if bf > 0:  # Left heavy
                    if self._get_balance_factor(node.left) >= 0:
                        self._right_rotate(node)
                    else:
                        self._left_rotate(node.left)
                        self._right_rotate(node)
                else:  # Right heavy
                    if self._get_balance_factor(node.right) <= 0:
                        self._left_rotate(node)
                    else:
                        self._right_rotate(node.right)
                        self._left_rotate(node)

                break

            else:
                # No rotation needed, check if height changed (Case 1: Promote)
                if new_height != old_height:
                    node.height = new_height
                    promotes += 1
                    node = node.parent  # Continue up
                else:
                    # Height didn't change, so ancestors won't be affected
                    break

        return promotes

    # Main functions:

    """searches for a node in the dictionary corresponding to the key (starting at the root)
    Time Complexity: O(log n) because of _search_from_node().
		
	@type key: int
	@param key: a key to be searched
	@rtype: (AVLNode,int)
	@returns: a tuple (x,e) where x is the node corresponding to key (or None if not found),
	and e is the number of edges on the path between the starting node and ending node+1.
	"""

    def search(self, key):
        if self.root is None or not self.root.is_real_node():
            return None, 0
        return self._search_from_node(self.root, key, 0)

    """Searches for a node with key k.

    Returns:
        A tuple (node, cost), where:
        - node: The node containing key k, or None if not found.
        - cost: The length of the search path + 1 (number of nodes accessed).
    Time Complexity: O(log n). Starts searching from the maximum node. worst case traverses the tree height, optimal for keys close to max.
        
	@type key: int
	@param key: a key to be searched
	@rtype: (AVLNode,int)
	@returns: a tuple (x,e) where x is the node corresponding to key (or None if not found),
	and e is the number of edges on the path between the starting node and ending node+1.
	"""

    def finger_search(self, key):

        current = self.max_node()
        edges = 0
        if current is None or not current.is_real_node():
            return None, 0

        # Case 1: k is larger than the maximum key in the tree
        if key > current.key:
            return None, 1

        # Phase 1: Ascent
        # Move up as long as the current node's key is strictly greater than k
        # and we haven't reached the root.
        while current.parent is not None and current.key > key:
            current = current.parent
            edges += 1

        # Phase 2: Descent
        # Perform a standard BST search from the current position
        return self._search_from_node(current, key, edges)

    """inserts a new node into the dictionary with corresponding key and value (starting at the root)
    Time Complexity: O(log n). Standard BST insertion involves traversing down the tree height, followed by rebalancing up to the root.

	@type key: int
	@pre: key currently does not appear in the dictionary
	@param key: key of item that is to be inserted to self
	@type val: string
	@param val: the value of the item
	@rtype: (AVLNode,int,int)
	@returns: a 3-tuple (x,e,h) where x is the new node,
	e is the number of edges on the path between the starting node and new node before rebalancing,
	and h is the number of PROMOTE cases during the AVL rebalancing
	"""

    def insert(self, key, val):

        # Case 0: Tree is empty
        if self.root is None or not self.root.is_real_node():
            self.root = AVLNode(key, val)
            self.root.height = 0
            # Initialize virtual children
            self.root.left = AVLNode(None, None)
            self.root.left.parent = self.root
            self.root.right = AVLNode(None, None)
            self.root.right.parent = self.root

            self._max_node = self.root
            self._size = 1
            return self.root, 0, 0

        # Phase 1: Search for insertion point (from Root)
        current = self.root
        parent = None
        edges = 0

        while current.is_real_node():
            parent = current
            edges += 1
            if key < current.key:
                current = current.left
            else:
                current = current.right

        # Phase 2: Create and link the new node
        new_node = AVLNode(key, val)
        new_node.height = 0
        new_node.parent = parent
        new_node.left = AVLNode(None, None)  # Virtual child
        new_node.left.parent = new_node
        new_node.right = AVLNode(None, None)  # Virtual child
        new_node.right.parent = new_node

        if key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

        # Update Tree State
        self._size += 1
        if key > self._max_node.key:
            self._max_node = new_node

        # Phase 3: Rebalance
        promotes = self._rebalance_after_insert(parent)

        return new_node, edges, promotes

    """inserts a new node into the dictionary with corresponding key and value, starting at the max
    Time Complexity: O(log n). In the worst case, we traverse up to the root and back down. For sorted inputs, it runs in amortized O(1).

	@type key: int
	@pre: key currently does not appear in the dictionary
	@param key: key of item that is to be inserted to self
	@type val: string
	@param val: the value of the item
	@rtype: (AVLNode,int,int)
	@returns: a 3-tuple (x,e,h) where x is the new node,
	e is the number of edges on the path between the starting node and new node before rebalancing,
	and h is the number of PROMOTE cases during the AVL rebalancing
	"""

    def finger_insert(self, key, val):
        # Case 0: Empty tree. Delegate to standard insert.
        if self.root is None or not self.root.is_real_node():
            return self.insert(key, val)

        # Start search from the maximum node ("The Finger")
        current = self._max_node
        edges = 0

        # Phase 1: Ascent
        # Move up as long as we are not at root AND current node is strictly larger than k.
        # We are looking for the first ancestor that is smaller than k (or the root).
        while current.parent is not None and current.key > key:
            current = current.parent
            edges += 1

        # Phase 2: Descent
        # From the node we reached (or the max node if k > max), perform standard BST search.
        parent = None
        while current.is_real_node():
            parent = current
            if key < current.key:
                current = current.left
            else:
                current = current.right
            edges += 1

        # Phase 3: Create and link the new node
        new_node = AVLNode(key, val)
        new_node.height = 0
        new_node.parent = parent
        new_node.left = AVLNode(None, None)  # Virtual child
        new_node.left.parent = new_node
        new_node.right = AVLNode(None, None)  # Virtual child
        new_node.right.parent = new_node

        if key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

        # Update Tree State
        self._size += 1
        if key > self._max_node.key:
            self._max_node = new_node

        # Phase 4: Rebalance
        promotes = self._rebalance_after_insert(parent)

        return new_node, edges, promotes

    """deletes node from the dictionary
    Time Complexity: O(log n). Requires searching for the node (downwards) and then rebalancing up to the root.

	@type node: AVLNode
	@pre: node is a real pointer to a node in self
	"""

    def delete(self, node):
        if (node is None) or (not node.is_real_node()):  # nothing to delete
            return
        self._size -= 1  # tree's size minus 1
        deleted_is_max = (
            self._max_node is node
        )  # true iff we want to delete the max node

        # CASE 1: node has TWO childs - swap with its successor, then delete successor
        if (node.left.is_real_node()) and (node.right.is_real_node()):
            # find successor = smallest node in the right subtree
            succ = node.right
            while succ.left.is_real_node():
                succ = succ.left

            # swap key/value between node and successor
            node.key, succ.key = succ.key, node.key
            node.value, succ.value = succ.value, node.value

            # now officially delete succ (which has at most one child)
            node = succ

        # all CASES: now node has at most ONE child (0 or 1)
        child = node.left if node.left is not None else node.right
        parent = node.parent

        # choose the (single) real child, if any
        if node.left.is_real_node() and not node.right.is_real_node():
            child = node.left
        elif node.right.is_real_node() and not node.left.is_real_node():
            child = node.right
        else:
            # leaf: both children are virtual - keep one of them as the new subtree
            child = node.left
        # connect child (real or virtual) to parent
        child.parent = parent

        # if node was the root, update root
        if parent is None:  # node was the root
            self.root = child
        else:
            if parent.left is node:
                parent.left = child
            else:
                parent.right = child

        # rebalance on the way up from the parent
        y = parent
        while (y is not None) and (y.is_real_node()):
            self._update_height(y)  # updating height
            bf = self._get_balance_factor(y)  # "criminal" BF(y)

            # Case BF(y) = +2
            if bf > 1:
                left_bf = self._get_balance_factor(y.left)
                if left_bf < 0:  # BF of the left child is -1
                    self._left_rotate(y.left)
                self._right_rotate(y)  # now anyways BF of the left child is 1 or 0

            # Case BF(y) = -2
            elif bf < -1:
                right_bf = self._get_balance_factor(y.right)
                if right_bf > 0:  # BF of the left child is +1
                    self._right_rotate(y.right)
                self._left_rotate(y)  # now anyways BF of the left child is -1 or 0

            # move upward: y <- parent(y)
            y = y.parent

        # if we deleted the max node, update the max node pointer
        if deleted_is_max:
            if self.root is None or not self.root.is_real_node():
                self._max_node = None
            else:
                current = self.root
                while current.right.is_real_node():
                    current = current.right
                self._max_node = current

        return

    """joins self with item and another AVLTree
    Time Complexity: O(abs(h1 - h2) + 1). We only traverse the spine of the taller tree down to the height of the shorter tree.

	@type tree2: AVLTree 
	@param tree2: a dictionary to be joined with self
	@type key: int 
	@param key: the key separting self and tree2
	@type val: string
	@param val: the value corresponding to key
	@pre: all keys in self are smaller than key and all keys in tree2 are larger than key,
	or the opposite way
	"""

    def join(self, tree2, key, val):
        # Handle empty tree cases
        if self.root is None or not self.root.is_real_node():
            tree2.insert(key, val)
            self.root = tree2.root
            self._size = tree2._size
            self._max_node = tree2._max_node
            return

        if tree2.root is None or not tree2.root.is_real_node():
            self.insert(key, val)
            return

        # Identify smaller (left_subtree) and larger (right_subtree) trees
        if self.root.key < key:
            left_subtree, right_subtree = self, tree2
        else:
            left_subtree, right_subtree = tree2, self

        # Create the connecting node
        x = AVLNode(key, val)

        # Get tree heights
        h1 = left_subtree._get_height(left_subtree.root)
        h2 = right_subtree._get_height(right_subtree.root)

        parent_for_balance = None

        # Case 1: Heights are similar
        if abs(h1 - h2) <= 1:
            x.left = left_subtree.root
            x.left.parent = x
            x.right = right_subtree.root
            x.right.parent = x
            left_subtree.root.parent = x
            right_subtree.root.parent = x
            x.height = max(h1, h2) + 1
            self.root = x

        # Case 2: left_subtree is shorter (Join to right_subtree's left side)
        elif h1 < h2:
            # Find insertion point on left side
            b = right_subtree.root
            while right_subtree._get_height(b) > h1 + 1:
                b = b.left

            parent_b = b.parent

            # Connect x between parent_b and b
            x.parent = parent_b
            x.left = left_subtree.root
            x.left.parent = x
            x.right = b
            b.parent = x

            if parent_b is not None:
                parent_b.left = x
            else:
                right_subtree.root = x
            x.height = 0  # Initialize height of x that will be updated later (when rebalancing)
            self.root = right_subtree.root
            parent_for_balance = x

        # Case 3: right_subtree is shorter (Join to left_subtree's right side)
        else:
            # Find insertion point on right side
            a = left_subtree.root
            while left_subtree._get_height(a) > h2 + 1:
                a = a.right

            parent_a = a.parent

            # Connect x between parent_a and a
            x.parent = parent_a
            x.right = right_subtree.root
            x.right.parent = x
            x.left = a
            a.parent = x

            if parent_a is not None:
                parent_a.right = x
            else:
                left_subtree.root = x
            x.height = 0  # Initialize height of x that will be updated later (when rebalancing)
            self.root = left_subtree.root
            parent_for_balance = x

        # Update size and max node
        self._max_node = right_subtree._max_node
        self._size = left_subtree._size + right_subtree._size + 1

        # Rebalance the tree
        if parent_for_balance:
            self._rebalance_after_insert(parent_for_balance)

    """splits the dictionary at a given node
    Time Complexity: O(log n). We traverse the path from the split node up to the root, performing a join operation (which is logarithmic) at each step.

	@type node: AVLNode
	@pre: node is in self
	@param node: the node in the dictionary to be used for the split
	@rtype: (AVLTree, AVLTree)
	@returns: a tuple (left, right), where left is an AVLTree representing the keys in the 
	dictionary smaller than node.key, and right is an AVLTree representing the keys in the 
	dictionary larger than node.key.
	"""

    def split(self, node):

        # Create initial left tree from left child
        left_tree = AVLTree()
        if node.left and node.left.is_real_node():
            left_tree.root = node.left
            left_tree.root.parent = None

            # Find max node for left tree
            curr = left_tree.root
            while curr.right and curr.right.is_real_node():
                curr = curr.right
            left_tree._max_node = curr

        # Create initial right tree from right child
        right_tree = AVLTree()
        if node.right and node.right.is_real_node():
            right_tree.root = node.right
            right_tree.root.parent = None

            # Find max node for right tree
            curr = right_tree.root
            while curr.right and curr.right.is_real_node():
                curr = curr.right
            right_tree._max_node = curr

        # Walk up to the root
        parent = node.parent
        while parent is not None:
            grandparent = parent.parent

            # Check if we came from the right child
            if parent.right == node:
                # Create tree from parent's left child
                temp_tree = AVLTree()
                if parent.left and parent.left.is_real_node():
                    temp_tree.root = parent.left
                    temp_tree.root.parent = None

                    # FIX: Update max_node for temp_tree
                    curr = temp_tree.root
                    while curr.right and curr.right.is_real_node():
                        curr = curr.right
                    temp_tree._max_node = curr

                # Join temp_tree and left_tree with parent
                temp_tree.join(left_tree, parent.key, parent.value)
                left_tree = temp_tree

            # Check if we came from the left child
            else:
                # Create tree from parent's right child
                temp_tree = AVLTree()
                if parent.right and parent.right.is_real_node():
                    temp_tree.root = parent.right
                    temp_tree.root.parent = None

                    # FIX: Update max_node for temp_tree
                    curr = temp_tree.root
                    while curr.right and curr.right.is_real_node():
                        curr = curr.right
                    temp_tree._max_node = curr

                # Join right_tree and temp_tree with parent
                right_tree.join(temp_tree, parent.key, parent.value)

            # Move up
            node = parent
            parent = grandparent

        return left_tree, right_tree

    """returns an array representing dictionary 
    Time Complexity: O(n). Performs an in-order traversal that visits every node in the tree exactly once.

	@rtype: list
	@returns: a sorted list according to key of touples (key, value) representing the data structure
	"""

    def avl_to_array(self):

        result = []

        def _in_order(node):
            """Helper function to perform in-order traversal recursively.
            Time Complexity: O(n). In-order traversal visits every node in the tree exactly once.
            """
            if node is None or not node.is_real_node():
                return
            _in_order(node.left)
            result.append((node.key, node.value))
            _in_order(node.right)

        _in_order(self.root)
        return result

    """returns the node with the maximal key in the dictionary

	@rtype: AVLNode
	@returns: the maximal node, None if the dictionary is empty
	"""

    def max_node(self):
        return self._max_node

    """returns the number of items in dictionary 

	@rtype: int
	@returns: the number of items in dictionary 
	"""

    def size(self):
        return self._size

    """returns the root of the tree representing the dictionary

	@rtype: AVLNode
	@returns: the root, None if the dictionary is empty
	"""

    def get_root(self):
        if self.root is None or not self.root.is_real_node():
            return None
        return self.root
