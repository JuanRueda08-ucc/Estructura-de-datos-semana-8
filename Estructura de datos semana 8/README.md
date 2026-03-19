# Task Manager — Singly Linked List

A desktop task management application built entirely in Python using Tkinter.  
The core data structure is a **manually implemented singly linked list** — no Python lists are used for task storage.

---

## Class Design

### 1. `TaskNode`
Represents **one node** in the singly linked list.

| Attribute     | Type       | Description                                |
|---------------|------------|--------------------------------------------|
| `task_id`     | `str`      | Unique identifier for the task             |
| `title`       | `str`      | Short title                                |
| `description` | `str`      | Detailed description                       |
| `priority`    | `str`      | `Low`, `Medium`, or `High`                 |
| `status`      | `str`      | `Pending` or `Completed`                   |
| `next`        | `TaskNode` | Reference to the **next node** (or `None`) |

Attributes are encapsulated with Python properties and setters that enforce valid values.

### 2. `TaskLinkedList`
Encapsulates **all singly linked list operations**.  
Internally it maintains a `_head` pointer and a `_size` counter — no Python list backs the storage.

Key methods:

| Method                    | Description                                      |
|---------------------------|--------------------------------------------------|
| `add_task_at_end()`       | Traverse to the tail and append                  |
| `add_task_at_beginning()` | Set the new node as head                         |
| `insert_task_after_id()`  | Find a node by ID and splice the new node after  |
| `delete_task_by_id()`     | Re-link the previous node's `next` pointer       |
| `search_task_by_id()`     | Linear traversal returning the matching node     |
| `search_task_by_title()`  | Case-insensitive substring search via traversal  |
| `update_task()`           | Modify title/description/priority of a node      |
| `mark_task_as_completed()`| Set a node's status to `Completed`               |
| `display_all_tasks()`     | Traverse and collect string representations      |
| `generate_chain_view()`   | Build a `[ID] Title → … → None` string          |
| `count_tasks()`           | Return the current size                          |
| `is_empty()`              | Check if head is `None`                          |
| `clear_tasks()`           | Reset head to `None`                             |

### 3. `TaskManagerGUI`
Encapsulates the **entire Tkinter front-end**.

- Renders input fields, buttons, a scrollable task display, and a chain visualization area.
- Delegates every operation to the `TaskLinkedList` instance — the GUI never manipulates nodes directly.
- Validates user input and shows feedback via `messagebox` dialogs.

---

## How the Singly Linked List Works

```
HEAD ──▶ [Node A] ──▶ [Node B] ──▶ [Node C] ──▶ None
```

- Each `TaskNode` stores task data **plus** a `next` pointer to the following node.
- There is **no array/index** — access is sequential from the head.
- **Adding at end**: traverse from head until `next` is `None`, then set `next` to the new node.
- **Adding at beginning**: set the new node's `next` to the current head, then update the head.
- **Inserting after a node**: find the target, splice the new node between the target and its successor.
- **Deleting**: re-link the previous node's `next` pointer to skip the deleted node.
- **Searching**: traverse node by node from head, comparing values.

The chain view in the GUI visually demonstrates this structure:

```
[T1] Design UI  →  [T2] Write Code  →  [T3] Test  →  None
```

---

## How to Run

### Prerequisites
- **Python 3.x** with **Tkinter** (included by default on Windows and most macOS/Linux installs).

### Steps

1. Open a terminal or command prompt.
2. Navigate to the project folder:
   ```
   cd "c:\Users\Edwin Rueda\Documents\Estructura de Datos\Estructura de datos semana 8"
   ```
3. Run the application:
   ```
   python task_manager.py
   ```
4. The GUI window will open — start adding and managing tasks!

> **Note:** No external packages are required. The application uses only the Python standard library.
