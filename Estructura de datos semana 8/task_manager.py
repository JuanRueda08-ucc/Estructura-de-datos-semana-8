"""
Task Management System Using a Singly Linked List
===================================================
Academic workshop project demonstrating Object-Oriented Programming
and singly linked list implementation with a Tkinter GUI.

Classes:
    - TaskNode:        Represents one node in the singly linked list.
    - TaskLinkedList:   Encapsulates all linked list operations.
    - TaskManagerGUI:   Tkinter-based graphical user interface.
"""

import tkinter as tk
from tkinter import ttk, messagebox


# =============================================================================
# CLASS: TaskNode
# =============================================================================
class TaskNode:
    """
    Represents a single node in the singly linked list.

    Each node stores information about one task and holds a reference
    to the next node in the chain.

    Attributes:
        task_id (str):     Unique identifier for the task.
        title (str):       Short title describing the task.
        description (str): Detailed description of the task.
        priority (str):    Priority level — 'Low', 'Medium', or 'High'.
        status (str):      Current status — 'Pending' or 'Completed'.
        next (TaskNode):   Reference to the next node (None if last).
    """

    def __init__(self, task_id: str, title: str, description: str,
                 priority: str = "Medium", status: str = "Pending"):
        self._task_id = task_id
        self._title = title
        self._description = description
        self._priority = priority
        self._status = status
        self.next = None  # Public: pointer to next node in the list

    # --- Properties (encapsulation) ---

    @property
    def task_id(self) -> str:
        return self._task_id

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str):
        self._title = value

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, value: str):
        self._description = value

    @property
    def priority(self) -> str:
        return self._priority

    @priority.setter
    def priority(self, value: str):
        if value not in ("Low", "Medium", "High"):
            raise ValueError("Priority must be 'Low', 'Medium', or 'High'.")
        self._priority = value

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str):
        if value not in ("Pending", "Completed"):
            raise ValueError("Status must be 'Pending' or 'Completed'.")
        self._status = value

    def __str__(self) -> str:
        return (f"[{self._task_id}] {self._title} | "
                f"Priority: {self._priority} | Status: {self._status}")


# =============================================================================
# CLASS: TaskLinkedList
# =============================================================================
class TaskLinkedList:
    """
    Encapsulates a singly linked list of TaskNode objects.

    The list maintains a head pointer.  Every mutation (add, insert,
    delete, clear, etc.) operates directly on the linked chain of nodes
    — no Python list is used for storage.
    """

    def __init__(self):
        self._head = None
        self._size = 0

    # ---- Queries ----

    def is_empty(self) -> bool:
        """Return True if the list contains no nodes."""
        return self._head is None

    def count_tasks(self) -> int:
        """Return the number of tasks in the list."""
        return self._size

    def search_task_by_id(self, task_id: str):
        """
        Traverse the list and return the node whose task_id matches.
        Returns None if not found.
        """
        current = self._head
        while current is not None:
            if current.task_id == task_id:
                return current
            current = current.next
        return None

    def search_task_by_title(self, title: str):
        """
        Traverse the list and return the first node whose title
        contains the search term (case-insensitive).
        Returns None if not found.
        """
        term = title.lower()
        current = self._head
        while current is not None:
            if term in current.title.lower():
                return current
            current = current.next
        return None

    # ---- Insertions ----

    def add_task_at_end(self, node: TaskNode) -> None:
        """Append a node at the tail of the list."""
        if self._head is None:
            self._head = node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = node
        self._size += 1

    def add_task_at_beginning(self, node: TaskNode) -> None:
        """Insert a node at the head of the list."""
        node.next = self._head
        self._head = node
        self._size += 1

    def insert_task_after_id(self, target_id: str, node: TaskNode) -> bool:
        """
        Insert *node* immediately after the node with *target_id*.
        Returns True on success, False if target_id is not found.
        """
        target = self.search_task_by_id(target_id)
        if target is None:
            return False
        node.next = target.next
        target.next = node
        self._size += 1
        return True

    # ---- Deletions ----

    def delete_task_by_id(self, task_id: str) -> bool:
        """
        Remove the node with the given task_id.
        Returns True on success, False if not found.
        """
        if self._head is None:
            return False

        # Special case: deleting the head
        if self._head.task_id == task_id:
            self._head = self._head.next
            self._size -= 1
            return True

        previous = self._head
        current = self._head.next
        while current is not None:
            if current.task_id == task_id:
                previous.next = current.next
                self._size -= 1
                return True
            previous = current
            current = current.next
        return False

    def clear_tasks(self) -> None:
        """Remove all nodes from the list."""
        self._head = None
        self._size = 0

    # ---- Updates ----

    def update_task(self, task_id: str, title: str = None,
                    description: str = None, priority: str = None) -> bool:
        """
        Update the fields of the node identified by task_id.
        Only non-None arguments are applied.
        Returns True on success, False if task_id not found.
        """
        node = self.search_task_by_id(task_id)
        if node is None:
            return False
        if title is not None:
            node.title = title
        if description is not None:
            node.description = description
        if priority is not None:
            node.priority = priority
        return True

    def mark_task_as_completed(self, task_id: str) -> bool:
        """
        Set the status of the node with *task_id* to 'Completed'.
        Returns True on success, False if not found.
        """
        node = self.search_task_by_id(task_id)
        if node is None:
            return False
        node.status = "Completed"
        return True

    # ---- Display helpers ----

    def display_all_tasks(self):
        """
        Return a temporary Python list of string representations
        of every node, in linked-list traversal order.
        Used solely for GUI display purposes.
        """
        result = []
        current = self._head
        while current is not None:
            result.append(
                f"ID: {current.task_id}\n"
                f"  Title:       {current.title}\n"
                f"  Description: {current.description}\n"
                f"  Priority:    {current.priority}\n"
                f"  Status:      {current.status}"
            )
            current = current.next
        return result

    def generate_chain_view(self) -> str:
        """
        Build a textual chain visualization such as:
            [T1] Task One  ->  [T2] Task Two  ->  None
        """
        if self._head is None:
            return "None  (empty list)"
        parts = []
        current = self._head
        while current is not None:
            parts.append(f"[{current.task_id}] {current.title}")
            current = current.next
        return "  →  ".join(parts) + "  →  None"


# =============================================================================
# CLASS: TaskManagerGUI
# =============================================================================
class TaskManagerGUI:
    """
    Tkinter-based graphical user interface for the Task Manager.

    Responsibilities:
        - Render all widgets (labels, entries, buttons, text areas).
        - Capture user input, validate it, and delegate operations
          to the underlying TaskLinkedList instance.
        - Display feedback via message boxes and status labels.
    """

    # ---- Colour palette & style constants ----
    BG_PRIMARY = "#1e1e2e"
    BG_SECONDARY = "#2a2a3d"
    BG_TERTIARY = "#33334d"
    FG_TEXT = "#e0e0ef"
    FG_MUTED = "#9090a8"
    ACCENT = "#7c6ff7"
    ACCENT_HOVER = "#9b8fff"
    SUCCESS = "#4ec9a0"
    DANGER = "#f44747"
    WARNING = "#ddb76f"
    FONT_FAMILY = "Segoe UI"
    FONT_SIZE = 10

    def __init__(self):
        self._task_list = TaskLinkedList()

        # ---- Root window ----
        self._root = tk.Tk()
        self._root.title("Task Manager — Singly Linked List")
        self._root.configure(bg=self.BG_PRIMARY)
        self._root.resizable(True, True)
        self._root.minsize(960, 700)

        # Try to start maximised (works on Windows; harmless elsewhere)
        try:
            self._root.state("zoomed")
        except tk.TclError:
            self._root.geometry("1100x780")

        # Shared fonts
        self._font = (self.FONT_FAMILY, self.FONT_SIZE)
        self._font_bold = (self.FONT_FAMILY, self.FONT_SIZE, "bold")
        self._font_title = (self.FONT_FAMILY, 14, "bold")
        self._font_chain = (self.FONT_FAMILY, self.FONT_SIZE)
        self._font_mono = ("Consolas", self.FONT_SIZE)

        # Configure ttk styles
        self._configure_styles()

        # Build UI sections
        self._build_header()
        self._build_body()

        # Initial refresh
        self._refresh_display()

    # ------------------------------------------------------------------ #
    #                          STYLE CONFIGURATION                        #
    # ------------------------------------------------------------------ #
    def _configure_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        # General frame
        style.configure("App.TFrame", background=self.BG_PRIMARY)
        style.configure("Card.TFrame", background=self.BG_SECONDARY)
        style.configure("Inner.TFrame", background=self.BG_SECONDARY)

        # Labels
        style.configure("App.TLabel",
                        background=self.BG_PRIMARY,
                        foreground=self.FG_TEXT,
                        font=self._font)
        style.configure("Card.TLabel",
                        background=self.BG_SECONDARY,
                        foreground=self.FG_TEXT,
                        font=self._font)
        style.configure("Title.TLabel",
                        background=self.BG_PRIMARY,
                        foreground=self.ACCENT,
                        font=(self.FONT_FAMILY, 18, "bold"))
        style.configure("Subtitle.TLabel",
                        background=self.BG_PRIMARY,
                        foreground=self.FG_MUTED,
                        font=(self.FONT_FAMILY, 10))
        style.configure("Section.TLabel",
                        background=self.BG_SECONDARY,
                        foreground=self.ACCENT,
                        font=self._font_title)
        style.configure("Status.TLabel",
                        background=self.BG_PRIMARY,
                        foreground=self.SUCCESS,
                        font=self._font)
        style.configure("Chain.TLabel",
                        background=self.BG_TERTIARY,
                        foreground=self.WARNING,
                        font=self._font_chain,
                        wraplength=900,
                        justify="left")

        # Buttons
        style.configure("Accent.TButton",
                        background=self.ACCENT,
                        foreground="#ffffff",
                        font=self._font_bold,
                        padding=(12, 6))
        style.map("Accent.TButton",
                  background=[("active", self.ACCENT_HOVER)])

        style.configure("Danger.TButton",
                        background=self.DANGER,
                        foreground="#ffffff",
                        font=self._font_bold,
                        padding=(12, 6))
        style.map("Danger.TButton",
                  background=[("active", "#ff6666")])

        style.configure("Success.TButton",
                        background=self.SUCCESS,
                        foreground="#1e1e2e",
                        font=self._font_bold,
                        padding=(12, 6))
        style.map("Success.TButton",
                  background=[("active", "#66ddb5")])

        # Entry / Combobox
        style.configure("App.TEntry",
                        fieldbackground=self.BG_TERTIARY,
                        foreground=self.FG_TEXT,
                        insertcolor=self.FG_TEXT,
                        font=self._font)
        style.configure("App.TCombobox",
                        fieldbackground=self.BG_TERTIARY,
                        foreground=self.FG_TEXT,
                        font=self._font)

        # Separator
        style.configure("App.TSeparator", background=self.ACCENT)

    # ------------------------------------------------------------------ #
    #                             HEADER                                  #
    # ------------------------------------------------------------------ #
    def _build_header(self):
        header = ttk.Frame(self._root, style="App.TFrame")
        header.pack(fill="x", padx=20, pady=(18, 4))

        ttk.Label(header, text="📋  Task Manager",
                  style="Title.TLabel").pack(side="left")

        self._status_var = tk.StringVar(value="Ready")
        ttk.Label(header, textvariable=self._status_var,
                  style="Status.TLabel").pack(side="right")

    # ------------------------------------------------------------------ #
    #                              BODY                                   #
    # ------------------------------------------------------------------ #
    def _build_body(self):
        body = ttk.Frame(self._root, style="App.TFrame")
        body.pack(fill="both", expand=True, padx=20, pady=10)

        # Left column — input form & actions
        left = ttk.Frame(body, style="App.TFrame")
        left.pack(side="left", fill="y", padx=(0, 10))

        self._build_input_form(left)
        self._build_action_buttons(left)
        self._build_search_section(left)

        # Right column — task display & chain view
        right = ttk.Frame(body, style="App.TFrame")
        right.pack(side="left", fill="both", expand=True)

        self._build_task_display(right)
        self._build_chain_view(right)

    # ---- Input Form ----
    def _build_input_form(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=16)
        card.pack(fill="x", pady=(0, 10))

        ttk.Label(card, text="Task Details",
                  style="Section.TLabel").grid(row=0, column=0,
                                                columnspan=2, sticky="w",
                                                pady=(0, 10))

        labels = ["Task ID", "Title", "Description", "Priority",
                  "After ID (for insert)"]
        self._entries = {}

        for i, label_text in enumerate(labels):
            ttk.Label(card, text=label_text + ":",
                      style="Card.TLabel").grid(row=i + 1, column=0,
                                                 sticky="w", pady=4, padx=(0, 8))

            if label_text == "Priority":
                combo = ttk.Combobox(card, values=["Low", "Medium", "High"],
                                     state="readonly", width=26,
                                     style="App.TCombobox")
                combo.set("Medium")
                combo.grid(row=i + 1, column=1, sticky="ew", pady=4)
                self._entries[label_text] = combo
            else:
                entry = ttk.Entry(card, width=28, style="App.TEntry")
                entry.grid(row=i + 1, column=1, sticky="ew", pady=4)
                self._entries[label_text] = entry

        card.columnconfigure(1, weight=1)

    # ---- Action Buttons ----
    def _build_action_buttons(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=16)
        card.pack(fill="x", pady=(0, 10))

        ttk.Label(card, text="Actions",
                  style="Section.TLabel").pack(anchor="w", pady=(0, 10))

        btn_defs = [
            ("Add Task at End",       "Accent",  self._on_add_end),
            ("Add Task at Beginning", "Accent",  self._on_add_beginning),
            ("Insert After ID",       "Accent",  self._on_insert_after),
            ("Update Task",           "Accent",  self._on_update),
            ("Mark as Completed",     "Success", self._on_mark_completed),
            ("Delete Task by ID",     "Danger",  self._on_delete),
            ("Clear All Tasks",       "Danger",  self._on_clear),
        ]

        for text, style_prefix, command in btn_defs:
            btn = ttk.Button(card, text=text,
                             style=f"{style_prefix}.TButton",
                             command=command)
            btn.pack(fill="x", pady=3)

    # ---- Search Section ----
    def _build_search_section(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=16)
        card.pack(fill="x")

        ttk.Label(card, text="Search",
                  style="Section.TLabel").pack(anchor="w", pady=(0, 10))

        row = ttk.Frame(card, style="Inner.TFrame")
        row.pack(fill="x", pady=3)
        ttk.Button(row, text="Search by ID",
                   style="Accent.TButton",
                   command=self._on_search_id).pack(side="left", padx=(0, 6))
        ttk.Button(row, text="Search by Title",
                   style="Accent.TButton",
                   command=self._on_search_title).pack(side="left")

        row2 = ttk.Frame(card, style="Inner.TFrame")
        row2.pack(fill="x", pady=(8, 0))
        ttk.Button(row2, text="Show All Tasks",
                   style="Accent.TButton",
                   command=self._refresh_display).pack(side="left", padx=(0, 6))
        ttk.Button(row2, text="Count Tasks",
                   style="Accent.TButton",
                   command=self._on_count).pack(side="left")

    # ---- Task Display ----
    def _build_task_display(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=16)
        card.pack(fill="both", expand=True, pady=(0, 10))

        ttk.Label(card, text="All Tasks (Linked List Order)",
                  style="Section.TLabel").pack(anchor="w", pady=(0, 8))

        self._task_text = tk.Text(card, wrap="word", state="disabled",
                                  bg=self.BG_TERTIARY, fg=self.FG_TEXT,
                                  font=self._font_mono,
                                  insertbackground=self.FG_TEXT,
                                  selectbackground=self.ACCENT,
                                  relief="flat", padx=10, pady=10)
        scrollbar = ttk.Scrollbar(card, command=self._task_text.yview)
        self._task_text.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        self._task_text.pack(side="left", fill="both", expand=True)

        # Configure text tags for coloured output
        self._task_text.tag_configure("header",
                                      foreground=self.ACCENT,
                                      font=(self.FONT_FAMILY, 11, "bold"))
        self._task_text.tag_configure("completed",
                                      foreground=self.SUCCESS)
        self._task_text.tag_configure("pending",
                                      foreground=self.WARNING)
        self._task_text.tag_configure("separator",
                                      foreground=self.FG_MUTED)
        self._task_text.tag_configure("highlight",
                                      foreground="#ffffff",
                                      background=self.ACCENT)

    # ---- Chain View ----
    def _build_chain_view(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=16)
        card.pack(fill="x")

        ttk.Label(card, text="Chain Visualization",
                  style="Section.TLabel").pack(anchor="w", pady=(0, 8))

        chain_frame = tk.Frame(card, bg=self.BG_TERTIARY, padx=12, pady=10)
        chain_frame.pack(fill="x")

        self._chain_var = tk.StringVar(value="None  (empty list)")
        self._chain_label = tk.Label(chain_frame,
                                     textvariable=self._chain_var,
                                     bg=self.BG_TERTIARY,
                                     fg=self.WARNING,
                                     font=self._font_chain,
                                     wraplength=850,
                                     justify="left",
                                     anchor="w")
        self._chain_label.pack(fill="x")

    # ------------------------------------------------------------------ #
    #                        INPUT HELPERS                                #
    # ------------------------------------------------------------------ #
    def _get_field(self, name: str) -> str:
        """Return the stripped text of a named entry/combobox."""
        widget = self._entries[name]
        return widget.get().strip()

    def _clear_inputs(self):
        """Reset all input fields to their defaults."""
        for name, widget in self._entries.items():
            if isinstance(widget, ttk.Combobox):
                widget.set("Medium")
            else:
                widget.delete(0, tk.END)

    def _set_status(self, text: str):
        self._status_var.set(text)

    # ------------------------------------------------------------------ #
    #                        REFRESH / DISPLAY                            #
    # ------------------------------------------------------------------ #
    def _refresh_display(self):
        """Re-render the task list and chain view from the linked list."""
        self._task_text.configure(state="normal")
        self._task_text.delete("1.0", tk.END)

        if self._task_list.is_empty():
            self._task_text.insert(tk.END, "  No tasks in the list.\n",
                                   "separator")
        else:
            tasks = self._task_list.display_all_tasks()
            for idx, task_str in enumerate(tasks):
                node_label = f"  Node {idx + 1}\n"
                self._task_text.insert(tk.END, node_label, "header")
                # Colour status line differently
                for line in task_str.split("\n"):
                    if "Status:" in line:
                        tag = "completed" if "Completed" in line else "pending"
                        self._task_text.insert(tk.END, "  " + line + "\n", tag)
                    else:
                        self._task_text.insert(tk.END, "  " + line + "\n")
                if idx < len(tasks) - 1:
                    self._task_text.insert(tk.END,
                                           "  " + "─" * 44 + "\n",
                                           "separator")

        self._task_text.configure(state="disabled")

        # Chain view
        self._chain_var.set(self._task_list.generate_chain_view())

        # Status
        count = self._task_list.count_tasks()
        self._set_status(f"{count} task{'s' if count != 1 else ''} in list")

    def _show_single_task(self, node: "TaskNode"):
        """Show a single task in the text area (for search results)."""
        self._task_text.configure(state="normal")
        self._task_text.delete("1.0", tk.END)

        self._task_text.insert(tk.END, "  Search Result\n", "header")
        info = (
            f"  ID:          {node.task_id}\n"
            f"  Title:       {node.title}\n"
            f"  Description: {node.description}\n"
            f"  Priority:    {node.priority}\n"
            f"  Status:      {node.status}\n"
        )
        tag = "completed" if node.status == "Completed" else "pending"
        for line in info.split("\n"):
            if "Status:" in line:
                self._task_text.insert(tk.END, line + "\n", tag)
            else:
                self._task_text.insert(tk.END, line + "\n")

        self._task_text.configure(state="disabled")

    # ------------------------------------------------------------------ #
    #                         EVENT HANDLERS                              #
    # ------------------------------------------------------------------ #
    def _on_add_end(self):
        node = self._validate_and_create_node()
        if node is None:
            return
        self._task_list.add_task_at_end(node)
        self._clear_inputs()
        self._refresh_display()
        self._set_status("Added at end")
        messagebox.showinfo("Done", "Task added at the end.")

    def _on_add_beginning(self):
        node = self._validate_and_create_node()
        if node is None:
            return
        self._task_list.add_task_at_beginning(node)
        self._clear_inputs()
        self._refresh_display()
        self._set_status("Added at beginning")
        messagebox.showinfo("Done", "Task added at the beginning.")

    def _on_insert_after(self):
        after_id = self._get_field("After ID (for insert)")
        if not after_id:
            messagebox.showwarning("Missing Field",
                                   "Enter the After ID first.")
            return
        node = self._validate_and_create_node()
        if node is None:
            return
        success = self._task_list.insert_task_after_id(after_id, node)
        if success:
            self._clear_inputs()
            self._refresh_display()
            self._set_status("Inserted after " + after_id)
            messagebox.showinfo("Done", "Task inserted.")
        else:
            messagebox.showerror("Error", "Target ID not found.")

    def _on_delete(self):
        task_id = self._get_field("Task ID")
        if not task_id:
            messagebox.showwarning("Missing Field", "Enter the Task ID.")
            return
        if self._task_list.delete_task_by_id(task_id):
            self._clear_inputs()
            self._refresh_display()
            self._set_status("Deleted")
            messagebox.showinfo("Done", "Task removed.")
        else:
            messagebox.showerror("Error", "Task ID not found.")

    def _on_search_id(self):
        task_id = self._get_field("Task ID")
        if not task_id:
            messagebox.showwarning("Missing Field", "Enter a Task ID.")
            return
        node = self._task_list.search_task_by_id(task_id)
        if node:
            self._show_single_task(node)
            self._set_status("Found")
        else:
            messagebox.showinfo("Not Found", "No match for that ID.")

    def _on_search_title(self):
        title = self._get_field("Title")
        if not title:
            messagebox.showwarning("Missing Field", "Enter a title.")
            return
        node = self._task_list.search_task_by_title(title)
        if node:
            self._show_single_task(node)
            self._set_status("Found")
        else:
            messagebox.showinfo("Not Found", "No match for that title.")

    def _on_update(self):
        task_id = self._get_field("Task ID")
        if not task_id:
            messagebox.showwarning("Missing Field", "Enter the Task ID.")
            return

        title = self._get_field("Title") or None
        description = self._get_field("Description") or None
        priority = self._get_field("Priority") or None

        if self._task_list.update_task(task_id, title, description, priority):
            self._clear_inputs()
            self._refresh_display()
            self._set_status("Updated")
            messagebox.showinfo("Done", "Task updated.")
        else:
            messagebox.showerror("Error", "Task ID not found.")

    def _on_mark_completed(self):
        task_id = self._get_field("Task ID")
        if not task_id:
            messagebox.showwarning("Missing Field", "Enter the Task ID.")
            return
        if self._task_list.mark_task_as_completed(task_id):
            self._clear_inputs()
            self._refresh_display()
            self._set_status("Completed")
            messagebox.showinfo("Done", "Task marked as completed.")
        else:
            messagebox.showerror("Error", "Task ID not found.")

    def _on_count(self):
        count = self._task_list.count_tasks()
        messagebox.showinfo("Count", "Total: " + str(count))

    def _on_clear(self):
        if self._task_list.is_empty():
            messagebox.showinfo("Info", "List is already empty.")
            return
        if messagebox.askyesno("Confirm", "Clear all tasks?"):
            self._task_list.clear_tasks()
            self._clear_inputs()
            self._refresh_display()
            self._set_status("Cleared")
            messagebox.showinfo("Done", "All tasks removed.")

    # ------------------------------------------------------------------ #
    #                        VALIDATION                                   #
    # ------------------------------------------------------------------ #
    def _validate_and_create_node(self):
        """
        Validate the input fields and return a new TaskNode,
        or None if validation fails.
        """
        task_id = self._get_field("Task ID")
        title = self._get_field("Title")
        description = self._get_field("Description")
        priority = self._get_field("Priority")

        if not task_id:
            messagebox.showwarning("Missing Field", "Task ID is required.")
            return None
        if not title:
            messagebox.showwarning("Missing Field", "Title is required.")
            return None
        if not description:
            messagebox.showwarning("Missing Field", "Description is required.")
            return None

        # Duplicate check
        if self._task_list.search_task_by_id(task_id) is not None:
            messagebox.showerror("Duplicate", "That ID already exists.")
            return None

        return TaskNode(task_id, title, description, priority)

    # ------------------------------------------------------------------ #
    #                            RUN                                      #
    # ------------------------------------------------------------------ #
    def run(self):
        """Start the Tkinter main loop."""
        self._root.mainloop()


# =============================================================================
# MAIN EXECUTION BLOCK
# =============================================================================
if __name__ == "__main__":
    app = TaskManagerGUI()
    app.run()
