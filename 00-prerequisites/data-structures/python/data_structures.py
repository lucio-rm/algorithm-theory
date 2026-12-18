"""
Core Data Structures Reference Implementation.

Module: 00-prerequisites/data-structures/python/data_structures.py
Translates and expands the canonical FIUBA AyED data structures (originally in Go)
into clean, type-annotated Python 3 using only the standard library.

Includes:
- DynamicStack (geometric doubling at 100% and halving at 25% load factor)
- LinkedQueue (pointer-based O(1) worst-case FIFO queue)
- SinglyLinkedList (with both Internal Iterator callback and External ListIterator)
- fnv1a_64 (64-bit Fowler-Noll-Vo hash function)
- ChainedHashTable (Separate Chaining dictionary with dynamic resizing)
- OpenAddressingHashTable (Linear/Quadratic probing with EMPTY/OCCUPIED/DELETED tombstones)
- BST (Binary Search Tree with 3-case Hibbard deletion, traversals, and range search)
- AVLTree (Self-balancing height-balanced BST with LL, RR, LR, RL rotations)
- BinaryHeap (Array-backed Min/Max Priority Queue with Floyd's O(n) bottom-up heapify)
- DisjointSet (Union-Find with Union by Rank and Path Compression)
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any, Callable, Generic, Iterator, Optional, TypeVar

T = TypeVar("T")
K = TypeVar("K")
V = TypeVar("V")


# =============================================================================
# 1. Dynamic Stack (Amortized O(1) Geometric Resizing with Hysteresis)
# =============================================================================


class DynamicStack(Generic[T]):
    """
    LIFO Stack backed by a dynamically resized array.
    Doubles capacity when full (n == C) and halves capacity when n <= C // 4.
    """

    MIN_CAPACITY: int = 8

    def __init__(self, initial_capacity: int = MIN_CAPACITY) -> None:
        cap = max(self.MIN_CAPACITY, initial_capacity)
        self._data: list[Optional[T]] = [None] * cap
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    @property
    def capacity(self) -> int:
        return len(self._data)

    def _resize(self, new_capacity: int) -> None:
        new_data: list[Optional[T]] = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data

    def push(self, item: T) -> None:
        if self._size == len(self._data):
            self._resize(len(self._data) * 2)
        self._data[self._size] = item
        self._size += 1

    def peek(self) -> T:
        if self.is_empty():
            raise IndexError("peek from empty DynamicStack")
        res = self._data[self._size - 1]
        assert res is not None
        return res

    def pop(self) -> T:
        if self.is_empty():
            raise IndexError("pop from empty DynamicStack")
        self._size -= 1
        item = self._data[self._size]
        self._data[self._size] = None  # Avoid loitering references
        if (
            self._size <= len(self._data) // 4
            and len(self._data) // 2 >= self.MIN_CAPACITY
        ):
            self._resize(len(self._data) // 2)
        assert item is not None
        return item

    def multitop(self, n: int) -> list[T]:
        """Return up to n elements from the top of the stack without mutating the stack."""
        count = min(max(0, n), self._size)
        result: list[T] = []
        for i in range(count):
            val = self._data[self._size - 1 - i]
            assert val is not None
            result.append(val)
        return result


# =============================================================================
# 2. Linked Queue (Worst-Case O(1) Pointer-Based FIFO Queue)
# =============================================================================


@dataclass
class _QueueNode(Generic[T]):
    value: T
    next: Optional[_QueueNode[T]] = None


class LinkedQueue(Generic[T]):
    """FIFO Queue implemented with singly linked nodes and head/tail pointers."""

    def __init__(self) -> None:
        self._head: Optional[_QueueNode[T]] = None
        self._tail: Optional[_QueueNode[T]] = None
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def enqueue(self, item: T) -> None:
        new_node = _QueueNode(value=item)
        if self._tail is None:
            self._head = new_node
            self._tail = new_node
        else:
            self._tail.next = new_node
            self._tail = new_node
        self._size += 1

    def peek(self) -> T:
        if self._head is None:
            raise IndexError("peek from empty LinkedQueue")
        return self._head.value

    def dequeue(self) -> T:
        if self._head is None:
            raise IndexError("dequeue from empty LinkedQueue")
        value = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return value


# =============================================================================
# 3. Singly Linked List with Internal and External Iterators
# =============================================================================


@dataclass
class _ListNode(Generic[T]):
    value: T
    next: Optional[_ListNode[T]] = None


class SinglyLinkedList(Generic[T]):
    """Singly linked list supporting O(1) ends, Internal Iterator, and External Cursor Iterator."""

    def __init__(self) -> None:
        self._head: Optional[_ListNode[T]] = None
        self._tail: Optional[_ListNode[T]] = None
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def insert_first(self, item: T) -> None:
        new_node = _ListNode(value=item, next=self._head)
        self._head = new_node
        if self._tail is None:
            self._tail = new_node
        self._size += 1

    def insert_last(self, item: T) -> None:
        new_node = _ListNode(value=item)
        if self._tail is None:
            self._head = new_node
            self._tail = new_node
        else:
            self._tail.next = new_node
            self._tail = new_node
        self._size += 1

    def peek_first(self) -> T:
        if self._head is None:
            raise IndexError("peek_first on empty SinglyLinkedList")
        return self._head.value

    def peek_last(self) -> T:
        if self._tail is None:
            raise IndexError("peek_last on empty SinglyLinkedList")
        return self._tail.value

    def delete_first(self) -> T:
        if self._head is None:
            raise IndexError("delete_first on empty SinglyLinkedList")
        val = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return val

    def iterate(self, visit: Callable[[T], bool]) -> None:
        """
        Internal iterator: calls `visit(item)` sequentially while `visit` returns True.
        Stops immediately if `visit(item)` returns False.
        """
        curr = self._head
        while curr is not None:
            if not visit(curr.value):
                break
            curr = curr.next

    def external_iterator(self) -> ListIterator[T]:
        """Return an External Iterator positioned at the head of the list."""
        return ListIterator(self)

    def kth_from_end(self, k: int) -> T:
        """
        Return the element k positions from the end (1-indexed: k=1 is the last element)
        in a single pass using two pointers without auxiliary structures.
        """
        if k <= 0:
            raise ValueError("k must be a positive integer.")
        fast = self._head
        for _ in range(k):
            if fast is None:
                raise IndexError("k exceeds list length.")
            fast = fast.next
        slow = self._head
        while fast is not None:
            assert slow is not None
            slow = slow.next
            fast = fast.next
        assert slow is not None
        return slow.value

    def __iter__(self) -> Iterator[T]:
        curr = self._head
        while curr is not None:
            yield curr.value
            curr = curr.next


class ListIterator(Generic[T]):
    """External cursor iterator for SinglyLinkedList supporting O(1) insert and delete."""

    def __init__(self, linked_list: SinglyLinkedList[T]) -> None:
        self._list = linked_list
        self._prev: Optional[_ListNode[T]] = None
        self._curr: Optional[_ListNode[T]] = linked_list._head

    def has_next(self) -> bool:
        return self._curr is not None

    def current(self) -> T:
        if self._curr is None:
            raise StopIteration("ListIterator is at the end of the list.")
        return self._curr.value

    def next(self) -> None:
        if self._curr is None:
            raise StopIteration("ListIterator cannot advance past the end.")
        self._prev = self._curr
        self._curr = self._curr.next

    def insert(self, item: T) -> None:
        """Insert `item` at the current cursor position in O(1) time; new item becomes current."""
        new_node = _ListNode(value=item, next=self._curr)
        if self._prev is None:
            self._list._head = new_node
        else:
            self._prev.next = new_node
        if self._curr is None:
            self._list._tail = new_node
        self._curr = new_node
        self._list._size += 1

    def delete(self) -> T:
        """Delete and return the element at the current cursor position in O(1) time."""
        if self._curr is None:
            raise StopIteration("Cannot delete at the end of ListIterator.")
        removed = self._curr
        val = removed.value
        next_node = removed.next
        if self._prev is None:
            self._list._head = next_node
        else:
            self._prev.next = next_node
        if next_node is None:
            self._list._tail = self._prev
        self._curr = next_node
        self._list._size -= 1
        return val


# =============================================================================
# 4. Hash Tables: FNV-1a, Separate Chaining, and Open Addressing with Tombstones
# =============================================================================


def fnv1a_64(key: Any) -> int:
    """Compute the 64-bit Fowler-Noll-Vo (FNV-1a) hash of any key."""
    data = str(key).encode("utf-8")
    h = 14695981039346656037
    prime = 1099511628211
    mask = (1 << 64) - 1
    for byte in data:
        h ^= byte
        h = (h * prime) & mask
    return h


class ChainedHashTable(Generic[K, V]):
    """
    Dictionary implemented via Separate Chaining (Open Hashing).
    Maintains load factor alpha = n / m <= 2.0 to guarantee O(1) expected operations.
    """

    MIN_CAPACITY: int = 11
    MAX_LOAD_FACTOR: float = 2.0

    def __init__(self, initial_capacity: int = MIN_CAPACITY) -> None:
        cap = max(self.MIN_CAPACITY, initial_capacity)
        self._buckets: list[list[tuple[K, V]]] = [[] for _ in range(cap)]
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    def _bucket_index(self, key: K, num_buckets: int) -> int:
        return fnv1a_64(key) % num_buckets

    def _resize(self, new_capacity: int) -> None:
        new_buckets: list[list[tuple[K, V]]] = [[] for _ in range(new_capacity)]
        for bucket in self._buckets:
            for k, v in bucket:
                idx = self._bucket_index(k, new_capacity)
                new_buckets[idx].append((k, v))
        self._buckets = new_buckets

    def put(self, key: K, value: V) -> None:
        if (self._size + 1) / len(self._buckets) > self.MAX_LOAD_FACTOR:
            self._resize(len(self._buckets) * 2 + 1)
        idx = self._bucket_index(key, len(self._buckets))
        bucket = self._buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1

    def get(self, key: K) -> V:
        idx = self._bucket_index(key, len(self._buckets))
        for k, v in self._buckets[idx]:
            if k == key:
                return v
        raise KeyError(key)

    def contains(self, key: K) -> bool:
        idx = self._bucket_index(key, len(self._buckets))
        return any(k == key for k, _ in self._buckets[idx])

    def remove(self, key: K) -> V:
        idx = self._bucket_index(key, len(self._buckets))
        bucket = self._buckets[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                if (
                    len(self._buckets) > self.MIN_CAPACITY
                    and self._size / len(self._buckets) < 0.25
                ):
                    self._resize(max(self.MIN_CAPACITY, len(self._buckets) // 2))
                return v
        raise KeyError(key)

    def keys(self) -> list[K]:
        return [k for bucket in self._buckets for k, _ in bucket]


class SlotState(Enum):
    EMPTY = 0
    OCCUPIED = 1
    DELETED = 2


@dataclass
class _HashSlot(Generic[K, V]):
    state: SlotState = SlotState.EMPTY
    key: Optional[K] = None
    value: Optional[V] = None


class OpenAddressingHashTable(Generic[K, V]):
    """
    Dictionary implemented via Open Addressing (Closed Hashing) with Linear Probing
    and explicit EMPTY / OCCUPIED / DELETED tombstone states.
    """

    MIN_CAPACITY: int = 16
    MAX_EFFECTIVE_LOAD: float = 0.70

    def __init__(self, initial_capacity: int = MIN_CAPACITY) -> None:
        cap = max(self.MIN_CAPACITY, initial_capacity)
        self._slots: list[_HashSlot[K, V]] = [_HashSlot() for _ in range(cap)]
        self._size: int = 0
        self._deleted_count: int = 0

    def __len__(self) -> int:
        return self._size

    def _find_slot(self, key: K) -> tuple[Optional[int], int]:
        """
        Probe for `key`.
        Returns (found_index, first_available_insert_index).
        """
        m = len(self._slots)
        start = fnv1a_64(key) % m
        first_available: Optional[int] = None

        for step in range(m):
            idx = (start + step) % m
            slot = self._slots[idx]
            if slot.state == SlotState.EMPTY:
                if first_available is None:
                    first_available = idx
                return None, first_available
            if slot.state == SlotState.DELETED:
                if first_available is None:
                    first_available = idx
            elif slot.state == SlotState.OCCUPIED and slot.key == key:
                return idx, idx

        assert first_available is not None
        return None, first_available

    def _resize(self, new_capacity: int) -> None:
        old_slots = self._slots
        self._slots = [_HashSlot() for _ in range(new_capacity)]
        self._size = 0
        self._deleted_count = 0
        for slot in old_slots:
            if slot.state == SlotState.OCCUPIED:
                assert slot.key is not None
                self.put(slot.key, slot.value)  # type: ignore[arg-type]

    def put(self, key: K, value: V) -> None:
        if (self._size + self._deleted_count + 1) / len(self._slots) > self.MAX_EFFECTIVE_LOAD:
            self._resize(len(self._slots) * 2)

        found_idx, insert_idx = self._find_slot(key)
        if found_idx is not None:
            self._slots[found_idx].value = value
            return

        target = self._slots[insert_idx]
        if target.state == SlotState.DELETED:
            self._deleted_count -= 1
        target.state = SlotState.OCCUPIED
        target.key = key
        target.value = value
        self._size += 1

    def get(self, key: K) -> V:
        found_idx, _ = self._find_slot(key)
        if found_idx is None:
            raise KeyError(key)
        return self._slots[found_idx].value  # type: ignore[return-value]

    def contains(self, key: K) -> bool:
        found_idx, _ = self._find_slot(key)
        return found_idx is not None

    def remove(self, key: K) -> V:
        found_idx, _ = self._find_slot(key)
        if found_idx is None:
            raise KeyError(key)
        slot = self._slots[found_idx]
        val = slot.value
        slot.state = SlotState.DELETED
        slot.key = None
        slot.value = None
        self._size -= 1
        self._deleted_count += 1
        if (
            len(self._slots) > self.MIN_CAPACITY
            and self._size / len(self._slots) < 0.15
        ):
            self._resize(max(self.MIN_CAPACITY, len(self._slots) // 2))
        return val  # type: ignore[return-value]

    def keys(self) -> list[K]:
        result: list[K] = []
        for slot in self._slots:
            if slot.state == SlotState.OCCUPIED and slot.key is not None:
                result.append(slot.key)
        return result


# =============================================================================
# 5. Binary Search Tree (BST) and Self-Balancing AVL Tree
# =============================================================================


@dataclass
class _BSTNode(Generic[K, V]):
    key: K
    value: V
    left: Optional[_BSTNode[K, V]] = None
    right: Optional[_BSTNode[K, V]] = None
    height: int = 0


class BST(Generic[K, V]):
    """Unbalanced Binary Search Tree supporting ordered queries and Hibbard deletion."""

    def __init__(self) -> None:
        self._root: Optional[_BSTNode[K, V]] = None
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    def put(self, key: K, value: V) -> None:
        self._root, inserted = self._put(self._root, key, value)
        if inserted:
            self._size += 1

    def _put(
        self, node: Optional[_BSTNode[K, V]], key: K, value: V
    ) -> tuple[_BSTNode[K, V], bool]:
        if node is None:
            return _BSTNode(key=key, value=value), True
        if key < node.key:  # type: ignore[operator]
            node.left, inserted = self._put(node.left, key, value)
            return node, inserted
        if key > node.key:  # type: ignore[operator]
            node.right, inserted = self._put(node.right, key, value)
            return node, inserted
        node.value = value
        return node, False

    def get(self, key: K) -> V:
        curr = self._root
        while curr is not None:
            if key < curr.key:  # type: ignore[operator]
                curr = curr.left
            elif key > curr.key:  # type: ignore[operator]
                curr = curr.right
            else:
                return curr.value
        raise KeyError(key)

    def contains(self, key: K) -> bool:
        try:
            self.get(key)
            return True
        except KeyError:
            return False

    def remove(self, key: K) -> V:
        self._root, removed_val = self._remove(self._root, key)
        self._size -= 1
        return removed_val

    def _remove(
        self, node: Optional[_BSTNode[K, V]], key: K
    ) -> tuple[Optional[_BSTNode[K, V]], V]:
        if node is None:
            raise KeyError(key)
        if key < node.key:  # type: ignore[operator]
            node.left, val = self._remove(node.left, key)
            return node, val
        if key > node.key:  # type: ignore[operator]
            node.right, val = self._remove(node.right, key)
            return node, val

        val = node.value
        if node.left is None:
            return node.right, val
        if node.right is None:
            return node.left, val

        # Two children: replace with inorder successor (minimum in right subtree)
        succ = node.right
        while succ.left is not None:
            succ = succ.left
        node.key = succ.key
        node.value = succ.value
        node.right, _ = self._remove(node.right, succ.key)
        return node, val

    def inorder_keys(self) -> list[K]:
        result: list[K] = []

        def _dfs(node: Optional[_BSTNode[K, V]]) -> None:
            if node is None:
                return
            _dfs(node.left)
            result.append(node.key)
            _dfs(node.right)

        _dfs(self._root)
        return result

    def range_search(self, low: K, high: K) -> list[tuple[K, V]]:
        """Return all (key, value) pairs with low <= key <= high in sorted order, pruning subtrees."""
        result: list[tuple[K, V]] = []

        def _search(node: Optional[_BSTNode[K, V]]) -> None:
            if node is None:
                return
            if low < node.key:  # type: ignore[operator]
                _search(node.left)
            if low <= node.key <= high:  # type: ignore[operator]
                result.append((node.key, node.value))
            if node.key < high:  # type: ignore[operator]
                _search(node.right)

        _search(self._root)
        return result


class AVLTree(BST[K, V]):
    """
    Self-balancing AVL Tree maintaining |height(left) - height(right)| <= 1 at all nodes
    via single (LL, RR) and double (LR, RL) rotations in O(log n) worst-case time.
    """

    @staticmethod
    def _height(node: Optional[_BSTNode[K, V]]) -> int:
        return -1 if node is None else node.height

    @classmethod
    def _update_height(cls, node: _BSTNode[K, V]) -> None:
        node.height = 1 + max(cls._height(node.left), cls._height(node.right))

    @classmethod
    def _balance_factor(cls, node: Optional[_BSTNode[K, V]]) -> int:
        if node is None:
            return 0
        return cls._height(node.left) - cls._height(node.right)

    @classmethod
    def _rotate_right(cls, z: _BSTNode[K, V]) -> _BSTNode[K, V]:
        y = z.left
        assert y is not None
        t3 = y.right
        y.right = z
        z.left = t3
        cls._update_height(z)
        cls._update_height(y)
        return y

    @classmethod
    def _rotate_left(cls, z: _BSTNode[K, V]) -> _BSTNode[K, V]:
        y = z.right
        assert y is not None
        t2 = y.left
        y.left = z
        z.right = t2
        cls._update_height(z)
        cls._update_height(y)
        return y

    @classmethod
    def _rebalance(cls, node: _BSTNode[K, V]) -> _BSTNode[K, V]:
        cls._update_height(node)
        bf = cls._balance_factor(node)

        # Left heavy
        if bf > 1:
            if cls._balance_factor(node.left) < 0:
                assert node.left is not None
                node.left = cls._rotate_left(node.left)  # LR case
            return cls._rotate_right(node)  # LL case

        # Right heavy
        if bf < -1:
            if cls._balance_factor(node.right) > 0:
                assert node.right is not None
                node.right = cls._rotate_right(node.right)  # RL case
            return cls._rotate_left(node)  # RR case

        return node

    def _put(
        self, node: Optional[_BSTNode[K, V]], key: K, value: V
    ) -> tuple[_BSTNode[K, V], bool]:
        if node is None:
            return _BSTNode(key=key, value=value, height=0), True
        if key < node.key:  # type: ignore[operator]
            node.left, inserted = self._put(node.left, key, value)
        elif key > node.key:  # type: ignore[operator]
            node.right, inserted = self._put(node.right, key, value)
        else:
            node.value = value
            return node, False
        return self._rebalance(node), inserted

    def _remove(
        self, node: Optional[_BSTNode[K, V]], key: K
    ) -> tuple[Optional[_BSTNode[K, V]], V]:
        if node is None:
            raise KeyError(key)
        if key < node.key:  # type: ignore[operator]
            node.left, val = self._remove(node.left, key)
        elif key > node.key:  # type: ignore[operator]
            node.right, val = self._remove(node.right, key)
        else:
            val = node.value
            if node.left is None:
                return node.right, val
            if node.right is None:
                return node.left, val
            succ = node.right
            while succ.left is not None:
                succ = succ.left
            node.key = succ.key
            node.value = succ.value
            node.right, _ = self._remove(node.right, succ.key)

        return self._rebalance(node), val

    @property
    def height(self) -> int:
        return self._height(self._root)

    def check_avl_invariant(self) -> bool:
        """Verify both the BST ordering invariant and the AVL balance invariant."""

        def _verify(
            node: Optional[_BSTNode[K, V]], low: Optional[K], high: Optional[K]
        ) -> tuple[bool, int]:
            if node is None:
                return True, -1
            if low is not None and not (low < node.key):  # type: ignore[operator]
                return False, -1
            if high is not None and not (node.key < high):  # type: ignore[operator]
                return False, -1
            ok_l, h_l = _verify(node.left, low, node.key)
            ok_r, h_r = _verify(node.right, node.key, high)
            if not (ok_l and ok_r):
                return False, -1
            if abs(h_l - h_r) > 1 or node.height != 1 + max(h_l, h_r):
                return False, -1
            return True, node.height

        ok, _ = _verify(self._root, None, None)
        return ok


# =============================================================================
# 6. Binary Heap (Min-Heap / Max-Heap with Floyd's O(n) Bottom-Up Heapify)
# =============================================================================


class BinaryHeap(Generic[T]):
    """
    Array-backed Binary Heap supporting custom comparator or min/max order,
    with O(n) bottom-up Floyd construction.
    """

    def __init__(
        self,
        items: Optional[list[T]] = None,
        is_max_heap: bool = False,
        key: Optional[Callable[[T], Any]] = None,
    ) -> None:
        self._data: list[T] = list(items) if items is not None else []
        self._is_max = is_max_heap
        self._key = key
        if len(self._data) > 1:
            self._floyd_heapify()

    def _prior(self, a: T, b: T) -> bool:
        """Return True if `a` has strictly higher priority than `b`."""
        ka = self._key(a) if self._key is not None else a
        kb = self._key(b) if self._key is not None else b
        return (ka > kb) if self._is_max else (ka < kb)

    def __len__(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def _sift_up(self, idx: int) -> None:
        while idx > 0:
            parent = (idx - 1) // 2
            if self._prior(self._data[idx], self._data[parent]):
                self._data[idx], self._data[parent] = self._data[parent], self._data[idx]
                idx = parent
            else:
                break

    def _sift_down(self, idx: int) -> None:
        n = len(self._data)
        while True:
            best = idx
            left = 2 * idx + 1
            right = 2 * idx + 2
            if left < n and self._prior(self._data[left], self._data[best]):
                best = left
            if right < n and self._prior(self._data[right], self._data[best]):
                best = right
            if best == idx:
                break
            self._data[idx], self._data[best] = self._data[best], self._data[idx]
            idx = best

    def _floyd_heapify(self) -> None:
        """Floyd's Theta(n) bottom-up heap construction."""
        for i in range(len(self._data) // 2 - 1, -1, -1):
            self._sift_down(i)

    def push(self, item: T) -> None:
        self._data.append(item)
        self._sift_up(len(self._data) - 1)

    def peek(self) -> T:
        if not self._data:
            raise IndexError("peek from empty BinaryHeap")
        return self._data[0]

    def pop(self) -> T:
        if not self._data:
            raise IndexError("pop from empty BinaryHeap")
        top = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return top


# =============================================================================
# 7. Disjoint-Set Union-Find (Union by Rank + Path Compression)
# =============================================================================


class DisjointSet(Generic[T]):
    """Disjoint-Set (Union-Find) forest with Union by Rank and Path Compression."""

    def __init__(self, elements: Optional[list[T]] = None) -> None:
        self._parent: dict[T, T] = {}
        self._rank: dict[T, int] = {}
        self._num_sets: int = 0
        if elements is not None:
            for el in elements:
                self.make_set(el)

    @property
    def num_sets(self) -> int:
        return self._num_sets

    def make_set(self, x: T) -> None:
        if x not in self._parent:
            self._parent[x] = x
            self._rank[x] = 0
            self._num_sets += 1

    def find(self, x: T) -> T:
        if x not in self._parent:
            raise KeyError(f"Element {x!r} not in DisjointSet.")
        # Iterative path compression (avoids recursion limit on deep initial chains)
        root = x
        while self._parent[root] != root:
            root = self._parent[root]
        curr = x
        while curr != root:
            nxt = self._parent[curr]
            self._parent[curr] = root
            curr = nxt
        return root

    def union(self, x: T, y: T) -> bool:
        """Merge the sets containing x and y. Return True if two distinct sets were merged."""
        rx = self.find(x)
        ry = self.find(y)
        if rx == ry:
            return False
        if self._rank[rx] < self._rank[ry]:
            self._parent[rx] = ry
        elif self._rank[rx] > self._rank[ry]:
            self._parent[ry] = rx
        else:
            self._parent[ry] = rx
            self._rank[rx] += 1
        self._num_sets -= 1
        return True

    def connected(self, x: T, y: T) -> bool:
        return self.find(x) == self.find(y)


def _run_self_tests() -> None:
    # 1. DynamicStack
    stack = DynamicStack[int]()
    for i in range(100):
        stack.push(i)
    assert len(stack) == 100
    assert stack.multitop(3) == [99, 98, 97]
    for i in range(99, -1, -1):
        assert stack.pop() == i
    assert stack.is_empty()
    assert stack.capacity == DynamicStack.MIN_CAPACITY

    # 2. LinkedQueue
    queue = LinkedQueue[int]()
    for i in range(50):
        queue.enqueue(i)
    for i in range(50):
        assert queue.dequeue() == i
    assert queue.is_empty()

    # 3. SinglyLinkedList + Internal/External Iterators + kth_from_end
    lst = SinglyLinkedList[int]()
    for v in [1, 5, 10, 3, 6, 8]:
        lst.insert_last(v)
    assert lst.kth_from_end(4) == 10
    assert lst.kth_from_end(1) == 8

    even_sum = 0

    def _accumulate_even(x: int) -> bool:
        nonlocal even_sum
        if x % 2 == 0:
            even_sum += x
        return True

    lst.iterate(_accumulate_even)
    assert even_sum == 10 + 6 + 8

    it = lst.external_iterator()
    it.insert(99)  # insert at head
    assert lst.peek_first() == 99
    assert it.delete() == 99

    # 4. ChainedHashTable & OpenAddressingHashTable (with Tombstone stress test)
    for table_cls in (ChainedHashTable, OpenAddressingHashTable):
        ht = table_cls()
        for i in range(200):
            ht.put(f"k_{i}", i * 10)
        assert len(ht) == 200
        for i in range(0, 200, 2):
            assert ht.remove(f"k_{i}") == i * 10
        assert len(ht) == 100
        for i in range(200):
            if i % 2 == 0:
                assert not ht.contains(f"k_{i}")
            else:
                assert ht.get(f"k_{i}") == i * 10
        # Re-insert deleted keys to test tombstone recycling
        for i in range(0, 200, 2):
            ht.put(f"k_{i}", i * 100)
        assert len(ht) == 200
        assert ht.get("k_0") == 0
        assert ht.get("k_2") == 200

    # 5. BST & AVLTree (including sorted insertion into AVLTree)
    avl = AVLTree[int, str]()
    for i in range(1, 256):
        avl.put(i, f"val_{i}")
    assert len(avl) == 255
    assert avl.height <= int(1.45 * 8)  # O(log n) height even on sorted insertions!
    assert avl.check_avl_invariant()
    assert [k for k, _ in avl.range_search(10, 15)] == [10, 11, 12, 13, 14, 15]
    for i in range(1, 256, 3):
        avl.remove(i)
    assert avl.check_avl_invariant()

    # 6. BinaryHeap (Floyd's O(n) heapify)
    raw = [42, 15, 8, 99, 23, 4, 16, 1, 77]
    min_heap = BinaryHeap(raw)
    popped = [min_heap.pop() for _ in range(len(raw))]
    assert popped == sorted(raw)

    max_heap = BinaryHeap(raw, is_max_heap=True)
    popped_max = [max_heap.pop() for _ in range(len(raw))]
    assert popped_max == sorted(raw, reverse=True)

    # 7. DisjointSet
    ds = DisjointSet(list(range(10)))
    assert ds.num_sets == 10
    ds.union(0, 1)
    ds.union(1, 2)
    ds.union(3, 4)
    assert ds.connected(0, 2)
    assert not ds.connected(0, 3)
    assert ds.num_sets == 7

    print("data_structures.py: all self-tests passed.")


if __name__ == "__main__":
    _run_self_tests()
