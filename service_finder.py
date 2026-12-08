"""
LOCAL SERVICE FINDER - Data Structures Project (CA4)
----------------------------------------------------
Finds the nearest available service provider (plumber, electrician,
tutor, AC repair) for a customer.

All data structures are written by us (no built-in shortcuts):
  CLO1 : why linked lists instead of arrays (see option 10)
  CLO2 : algorithms + Big-O (see option 10)
  CLO3 : linear search, binary search, bubble sort, insertion sort
  CLO4 : singly, doubly and circular linked lists
  CLO5 : binary search tree, graph with BFS and DFS

Run:  python service_finder.py
"""

import random
import time


# ============================================================
# SECTION 1: PROVIDER DATA
# ============================================================
class Provider:
    def __init__(self, pid, name, skill, area, rating, experience, available=True):
        self.pid = pid
        self.name = name
        self.skill = skill
        self.area = area
        self.rating = rating
        self.experience = experience  # years
        self.available = available

    def __str__(self):
        status = "Available" if self.available else "Busy"
        return (f"ID {self.pid:<4} {self.name:<10} {self.skill:<12} "
                f"Area {self.area:<2} Rating {self.rating:<4} "
                f"Exp {self.experience}y  {status}")


# ============================================================
# SECTION 2: SINGLY LINKED LIST  (main list of providers)   [CLO4]
# ============================================================
class SNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def add(self, provider):
        """Insert at head. Time O(1)."""
        node = SNode(provider)
        node.next = self.head
        self.head = node
        self.size += 1

    def delete(self, pid):
        """Delete by ID. Re-point one link, no shifting. Time O(n)."""
        cur, prev = self.head, None
        while cur:
            if cur.data.pid == pid:
                if prev:
                    prev.next = cur.next
                else:
                    self.head = cur.next
                self.size -= 1
                return cur.data
            prev, cur = cur, cur.next
        return None

    def to_array(self):
        """Copy to a Python list (needed for binary search / sorting)."""
        arr, cur = [], self.head
        while cur:
            arr.append(cur.data)
            cur = cur.next
        return arr

    def display(self):
        cur = self.head
        if not cur:
            print("  (no providers)")
        while cur:
            print("  " + str(cur.data))
            cur = cur.next


# ============================================================
# SECTION 3: DOUBLY LINKED LIST  (job history, back/forth)  [CLO4]
# ============================================================
class DNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def add(self, job):
        """Append at tail. Time O(1) because we keep a tail pointer."""
        node = DNode(job)
        if not self.head:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self.current = self.tail

    def go_prev(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
            return self.current.data
        return None

    def go_next(self):
        if self.current and self.current.next:
            self.current = self.current.next
            return self.current.data
        return None


# ============================================================
# SECTION 4: CIRCULAR LINKED LIST  (fair job rotation)      [CLO4]
# ============================================================
class CircularLinkedList:
    def __init__(self):
        self.tail = None      # tail.next is the head
        self.pointer = None   # whose turn it is

    def add(self, provider):
        node = SNode(provider)
        if not self.tail:
            node.next = node
            self.tail = node
            self.pointer = node
        else:
            node.next = self.tail.next
            self.tail.next = node
            self.tail = node

    def next_available(self):
        """Move round the circle until an available provider is found."""
        if not self.pointer:
            return None
        start = self.pointer
        while True:
            candidate = self.pointer.data
            self.pointer = self.pointer.next   # turn moves on
            if candidate.available:
                return candidate
            if self.pointer == start:
                return None


# ============================================================
# SECTION 5: SEARCHING                                      [CLO3]
# ============================================================
def linear_search_by_name(providers, name):
    """Check one by one. Time O(n), space O(1). Works on unsorted data."""
    results = []
    for p in providers:
        if name.lower() in p.name.lower():
            results.append(p)
    return results


def binary_search_by_id(sorted_providers, pid):
    """Halve the range each step. Time O(log n). Needs data sorted by ID."""
    low, high = 0, len(sorted_providers) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_providers[mid].pid == pid:
            return sorted_providers[mid]
        elif sorted_providers[mid].pid < pid:
            low = mid + 1
        else:
            high = mid - 1
    return None


# ============================================================
# SECTION 6: SORTING                                        [CLO3]
# ============================================================
def bubble_sort(arr, key, reverse=False):
    """Swap neighbours until sorted. Time O(n^2), space O(1)."""
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            left, right = key(a[j]), key(a[j + 1])
            if (left < right) if reverse else (left > right):
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


def insertion_sort(arr, key, reverse=False):
    """Insert each item into the sorted part. O(n^2) worst, O(n) if nearly sorted."""
    a = arr[:]
    for i in range(1, len(a)):
        item = a[i]
        j = i - 1
        while j >= 0 and ((key(a[j]) < key(item)) if reverse else (key(a[j]) > key(item))):
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = item
    return a


# ============================================================
# SECTION 7: BINARY SEARCH TREE  (provider IDs)             [CLO5]
# ============================================================
class BSTNode:
    def __init__(self, provider):
        self.provider = provider
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, provider):
        """Average O(log n), worst O(n) if IDs come in sorted order."""
        node = BSTNode(provider)
        if not self.root:
            self.root = node
            return
        cur = self.root
        while True:
            if provider.pid < cur.provider.pid:
                if cur.left is None:
                    cur.left = node
                    return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = node
                    return
                cur = cur.right

    def search(self, pid):
        cur, steps = self.root, 0
        while cur:
            steps += 1
            if pid == cur.provider.pid:
                return cur.provider, steps
            cur = cur.left if pid < cur.provider.pid else cur.right
        return None, steps

    def inorder(self):
        result = []

        def walk(node):
            if node:
                walk(node.left)
                result.append(node.provider.pid)
                walk(node.right)
        walk(self.root)
        return result

    def delete(self, pid):
        self.root = self._delete(self.root, pid)

    def _delete(self, node, pid):
        if node is None:
            return None
        if pid < node.provider.pid:
            node.left = self._delete(node.left, pid)
        elif pid > node.provider.pid:
            node.right = self._delete(node.right, pid)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            succ = node.right
            while succ.left:
                succ = succ.left
            node.provider = succ.provider
            node.right = self._delete(node.right, succ.provider.pid)
        return node


# ============================================================
# SECTION 8: GRAPH, BFS and DFS  (areas and roads)          [CLO5]
# ============================================================
class Graph:
    def __init__(self):
        self.adj = {}   # adjacency list

    def add_edge(self, a, b):
        self.adj.setdefault(a, [])
        self.adj.setdefault(b, [])
        self.adj[a].append(b)
        self.adj[b].append(a)

    def bfs(self, start):
        """Visit nearest areas first. Returns list of (area, distance).
        Time O(V + E), space O(V)."""
        visited = {start}
        queue = [(start, 0)]
        order = []
        while queue:
            area, dist = queue.pop(0)
            order.append((area, dist))
            for nb in self.adj[area]:
                if nb not in visited:
                    visited.add(nb)
                    queue.append((nb, dist + 1))
        return order

    def dfs(self, start):
        """Go deep first. Time O(V + E), space O(V)."""
        visited, order = set(), []

        def go(area):
            visited.add(area)
            order.append(area)
            for nb in self.adj[area]:
                if nb not in visited:
                    go(nb)
        go(start)
        return order

    def shortest_path(self, start, goal):
        """Fewest roads from start to goal using BFS. Returns a list of areas.
        Time O(V + E), space O(V)."""
        parent = {start: None}
        queue = [start]
        while queue:
            area = queue.pop(0)
            if area == goal:
                break
            for nb in self.adj[area]:
                if nb not in parent:
                    parent[nb] = area
                    queue.append(nb)
        if goal not in parent:
            return []
        path, cur = [], goal
        while cur is not None:
            path.append(cur)
            cur = parent[cur]
        return path[::-1]

    def show(self):
        for area in sorted(self.adj):
            print(f"  {area} -> {', '.join(sorted(self.adj[area]))}")


# ============================================================
# SECTION 9: SAMPLE DATA
# ============================================================
class System:
    """Holds every structure together."""

    def __init__(self):
        self.providers = SinglyLinkedList()     # CLO4
        self.bst = BST()                        # CLO5
        self.graph = Graph()                    # CLO5
        self.history = {}                       # pid -> DoublyLinkedList
        self.rotation = {}                      # skill -> CircularLinkedList
        self.load_sample_data()

    def register(self, p, index_in_bst=True):
        self.providers.add(p)
        if index_in_bst:
            self.bst.insert(p)
        self.history[p.pid] = DoublyLinkedList()
        self.history[p.pid].add("Registered on platform")
        self.rotation.setdefault(p.skill, CircularLinkedList()).add(p)

    def remove(self, pid):
        p = self.providers.delete(pid)
        if p:
            self.bst.delete(pid)
            self.history.pop(pid, None)
            p.available = False   # stays in rotation but is skipped
        return p

    def load_sample_data(self):
        roads = [("A", "B"), ("B", "C"), ("C", "D"), ("B", "E"),
                 ("E", "F"), ("D", "G"), ("F", "G"), ("G", "H")]
        for a, b in roads:
            self.graph.add_edge(a, b)

        data = [
            (101, "Ravi", "Plumber", "A", 4.5, 8, True),
            (102, "Sunita", "Electrician", "B", 4.8, 10, True),
            (103, "Aman", "Tutor", "C", 4.2, 3, True),
            (104, "Priya", "AC Repair", "D", 4.6, 6, False),
            (105, "Karan", "Plumber", "C", 4.0, 4, True),
            (106, "Neha", "Tutor", "E", 4.9, 9, True),
            (107, "Imran", "Electrician", "F", 4.3, 5, True),
            (108, "Deepa", "AC Repair", "G", 4.7, 7, True),
            (109, "Vikas", "Plumber", "H", 3.9, 2, True),
            (110, "Meera", "Electrician", "A", 4.1, 3, True),
            (111, "Arjun", "Tutor", "B", 4.4, 5, False),
            (112, "Salma", "AC Repair", "B", 4.2, 4, True),
            (113, "Rohit", "Plumber", "D", 4.6, 6, True),
            (114, "Kavya", "Electrician", "H", 4.5, 8, True),
            (115, "Dev", "AC Repair", "F", 3.8, 1, True),
            (116, "Zoya", "Plumber", "A", 4.9, 5, True),
            (117, "Manoj", "Electrician", "B", 4.0, 2, True),
            (118, "Tara", "Tutor", "C", 4.7, 6, True),
        ]
        providers = []
        for d in data:
            p = Provider(*d)
            providers.append(p)
            self.register(p, index_in_bst=False)

        # Insert the IDs into the BST in "middle first" order so the tree is
        # balanced. Inserting 101, 102, 103... in order would give a chain
        # (every node has only a right child), and lookups would be O(n).
        providers.sort(key=lambda p: p.pid)

        def insert_balanced(items):
            if not items:
                return
            mid = len(items) // 2
            self.bst.insert(items[mid])
            insert_balanced(items[:mid])
            insert_balanced(items[mid + 1:])
        insert_balanced(providers)

        # A few past jobs, so the Job History page has content from the start.
        sample_jobs = {
            101: ["Fixed kitchen tap leak", "Replaced bathroom pipe"],
            102: ["Rewired living room", "Installed ceiling fan", "Repaired fuse box"],
            106: ["Maths tuition: algebra", "Physics tuition: motion"],
            108: ["AC gas refill", "AC servicing"],
            113: ["Water tank pipe repair"],
            116: ["Fixed leaking sink"],
        }
        for pid, jobs in sample_jobs.items():
            for job in jobs:
                self.history[pid].add(job)


# ============================================================
# SECTION 10: MENU FUNCTIONS
# ============================================================
def ask_int(text):
    try:
        return int(input(text))
    except ValueError:
        print("  Please enter a number.")
        return None


def register_provider(s):
    pid = ask_int("  Provider ID (number): ")
    if pid is None:
        return
    if s.bst.search(pid)[0]:
        print("  That ID already exists.")
        return
    name = input("  Name: ").strip()
    skill = input("  Skill (Plumber/Electrician/Tutor/AC Repair): ").strip().title()
    area = input("  Area (A-H): ").strip().upper()
    if area not in s.graph.adj:
        print("  Unknown area. Use A to H.")
        return
    try:
        rating = float(input("  Rating (0-5): "))
        exp = int(input("  Experience (years): "))
    except ValueError:
        print("  Invalid number.")
        return
    s.register(Provider(pid, name, skill, area, rating, exp))
    print("  Provider registered (added to linked list, BST and rotation).")


def delete_provider(s):
    pid = ask_int("  ID to delete: ")
    if pid is None:
        return
    p = s.remove(pid)
    print(f"  Deleted {p.name}." if p else "  ID not found.")


def search_menu(s):
    print("  1. Linear search by name   2. Binary search by ID")
    c = input("  Choice: ").strip()
    if c == "1":
        name = input("  Name (or part of it): ")
        t = time.perf_counter()
        res = linear_search_by_name(s.providers.to_array(), name)
        t = (time.perf_counter() - t) * 1e6
        for p in res:
            print("  " + str(p))
        print(f"  {len(res)} found | linear search O(n) | {t:.1f} microseconds")
    elif c == "2":
        pid = ask_int("  ID: ")
        if pid is None:
            return
        arr = insertion_sort(s.providers.to_array(), key=lambda p: p.pid)
        print("  (IDs were sorted first, because binary search needs sorted data)")
        t = time.perf_counter()
        p = binary_search_by_id(arr, pid)
        t = (time.perf_counter() - t) * 1e6
        print("  " + (str(p) if p else "Not found."))
        print(f"  binary search O(log n) | {t:.1f} microseconds")


def sort_menu(s):
    print("  Sort by: 1. Rating (high to low)  2. Experience  3. Name  4. ID")
    c = input("  Choice: ").strip()
    keys = {"1": (lambda p: p.rating, True), "2": (lambda p: p.experience, True),
            "3": (lambda p: p.name, False), "4": (lambda p: p.pid, False)}
    if c not in keys:
        return
    key, rev = keys[c]
    print("  Method: 1. Bubble sort  2. Insertion sort")
    m = input("  Choice: ").strip()
    func = bubble_sort if m == "1" else insertion_sort
    t = time.perf_counter()
    res = func(s.providers.to_array(), key, rev)
    t = (time.perf_counter() - t) * 1e6
    for p in res:
        print("  " + str(p))
    print(f"  {'Bubble' if m == '1' else 'Insertion'} sort | {t:.1f} microseconds")
    if input("  Show timing comparison on 20/200/1000 items? (y/n): ").lower() == "y":
        timing_comparison()


def timing_comparison():
    print(f"\n  {'Items':<8}{'Bubble (ms)':<16}{'Insertion (ms)':<16}")
    for n in (20, 200, 1000):
        arr = [Provider(i, "x", "x", "A", round(random.uniform(1, 5), 1), 1)
               for i in range(n)]
        t = time.perf_counter()
        bubble_sort(arr, key=lambda p: p.rating)
        tb = (time.perf_counter() - t) * 1000
        t = time.perf_counter()
        insertion_sort(arr, key=lambda p: p.rating)
        ti = (time.perf_counter() - t) * 1000
        print(f"  {n:<8}{tb:<16.2f}{ti:<16.2f}")
    print("  Both grow roughly with n squared; insertion sort is usually faster.")


def find_nearest(s):
    skill = input("  Skill needed: ").strip().title()
    area = input("  Your area (A-H): ").strip().upper()
    if area not in s.graph.adj:
        print("  Unknown area.")
        return
    print("\n  Searching outward from your area (BFS):")
    arr = s.providers.to_array()
    found = False
    for a, dist in s.graph.bfs(area):
        matches = [p for p in arr if p.area == a and p.skill == skill and p.available]
        matches = insertion_sort(matches, key=lambda p: p.rating, reverse=True)
        if matches:
            found = True
            print(f"  Area {a} ({dist} road(s) away):")
            for p in matches:
                print("     " + str(p))
    if not found:
        print("  No available provider found for that skill.")


def view_history(s):
    pid = ask_int("  Provider ID: ")
    if pid is None or pid not in s.history:
        print("  ID not found.")
        return
    h = s.history[pid]
    print(f"  Current job: {h.current.data}")
    while True:
        c = input("  [p] previous  [n] next  [q] quit: ").strip().lower()
        if c == "q":
            break
        r = h.go_prev() if c == "p" else h.go_next() if c == "n" else "?"
        if r == "?":
            continue
        print(f"  -> {r}" if r else "  (no more entries in that direction)")


def assign_job(s):
    skill = input("  Skill needed: ").strip().title()
    circle = s.rotation.get(skill)
    if not circle:
        print("  No providers with that skill.")
        return
    p = circle.next_available()
    if not p:
        print("  Nobody with that skill is available.")
        return
    job = input("  Job description: ").strip() or "Service visit"
    s.history[p.pid].add(job)
    print(f"  Job given to {p.name} (ID {p.pid}). The turn moves to the next provider.")


def bst_search(s):
    pid = ask_int("  ID: ")
    if pid is None:
        return
    p, steps = s.bst.search(pid)
    print("  " + (str(p) if p else "Not found."))
    print(f"  Found in {steps} step(s). Inorder IDs: {s.bst.inorder()}")


def show_map(s):
    print("  Area map (adjacency list):")
    s.graph.show()
    start = input("  Start area for traversal (A-H): ").strip().upper()
    if start not in s.graph.adj:
        return
    print("  BFS order:", " -> ".join(f"{a}({d})" for a, d in s.graph.bfs(start)))
    print("  DFS order:", " -> ".join(s.graph.dfs(start)))


def route_menu(s):
    a = input("  From area (A-H): ").strip().upper()
    b = input("  To area (A-H): ").strip().upper()
    if a not in s.graph.adj or b not in s.graph.adj:
        print("  Unknown area.")
        return
    path = s.graph.shortest_path(a, b)
    print("  Shortest route: " + " -> ".join(path) + f"  ({len(path) - 1} road(s))")


def show_complexity():
    print("""
  WHY LINKED LISTS, NOT ARRAYS? (CLO1)
  Providers join and leave all the time. In an array, deleting from the
  middle shifts every later element. In a linked list we only re-point
  one link. So the main list is a linked list.

  TIME AND SPACE COMPLEXITY (CLO2)
  Operation                          Time          Space
  ---------------------------------  ------------  --------
  Add provider (head of list)        O(1)          O(1)
  Delete provider (linked list)      O(n)          O(1)
  Linear search                      O(n)          O(1)
  Binary search (sorted array)       O(log n)      O(1)
  Bubble sort                        O(n^2)        O(1)
  Insertion sort                     O(n^2)*       O(1)
  BST insert / search (average)      O(log n)      O(1)
  BST worst case (sorted input)      O(n)          O(1)
  BFS / DFS                          O(V + E)      O(V)
  Doubly list: add / prev / next     O(1)          O(1)
  Shortest route (BFS)               O(V + E)      O(V)
  Circular list: next turn           O(n) worst    O(1)
  * O(n) if the data is nearly sorted

  LINKED LIST TYPES (CLO4)
  Singly   : one direction, least memory   -> main provider list
  Doubly   : both directions, more memory  -> job history
  Circular : last points to first, loops   -> fair job rotation
""")


# ============================================================
# SECTION 11: MAIN MENU
# ============================================================
def main():
    s = System()
    menu = """
===== LOCAL SERVICE FINDER =====
 1. Register a provider
 2. Display all providers
 3. Search a provider (linear / binary)
 4. Sort providers (bubble / insertion)
 5. Find nearest providers for a service (BFS)
 6. View a provider's job history (previous / next)
 7. Assign next job fairly (rotating order)
 8. Search provider by ID (BST)
 9. Show area map and BFS / DFS traversal
10. Show time complexity and CLO notes
11. Delete a provider
12. Shortest route between two areas
 0. Exit"""
    actions = {
        "1": register_provider, "3": search_menu, "4": sort_menu,
        "5": find_nearest, "6": view_history, "7": assign_job,
        "8": bst_search, "9": show_map, "11": delete_provider,
        "12": route_menu,
    }
    while True:
        print(menu)
        c = input("Enter choice: ").strip()
        if c == "0":
            print("Goodbye!")
            break
        elif c == "2":
            s.providers.display()
        elif c == "10":
            show_complexity()
        elif c in actions:
            actions[c](s)
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
