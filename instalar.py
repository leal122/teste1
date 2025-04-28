
import tkinter as tk
from tkinter import simpledialog, filedialog, messagebox
import json
import os
import subprocess  # Para abrir arquivos com o aplicativo padrão do sistema

class TreeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Organizational Tree App")

        # Configuração da área de desenho (Canvas) para a árvore
        self.canvas = tk.Canvas(self.root, bg="white", scrollregion=(0, 0, 2000, 2000))
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Adicionando barras de rolagem para o Canvas
        self.scroll_x = tk.Scrollbar(self.root, orient="horizontal", command=self.canvas.xview)
        self.scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        self.canvas.config(xscrollcommand=self.scroll_x.set)

        self.scroll_y = tk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.config(yscrollcommand=self.scroll_y.set)

        # Criação do nó raiz
        self.root_node = TreeNode("Root", x=300, y=100)
        self.nodes = [self.root_node]
        self.selected_node = None
        self.dragging_node = None

        # Mapear IDs dos nós e linhas
        self.node_ids = {}
        self.line_ids = []

        self.create_buttons()
        self.draw_tree()

        # Configuração de eventos para clique e arraste
        self.canvas.bind("<Button-1>", self.on_single_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_drop)
        self.canvas.bind("<Double-Button-1>", self.on_double_click)  # Adicionando duplo clique

    def create_buttons(self):
        # Criando botões para movimentação e controle dos nós
        control_frame = tk.Frame(self.root)
        control_frame.pack(side=tk.BOTTOM, fill=tk.X)

        # Botões de movimentação
        move_frame = tk.Frame(control_frame)
        move_frame.grid(row=0, column=0, padx=5)

        tk.Button(move_frame, text="⬆", command=lambda: self.move_selected_node(0, -20)).grid(row=0, column=1)
        tk.Button(move_frame, text="⬅", command=lambda: self.move_selected_node(-20, 0)).grid(row=1, column=0)
        tk.Button(move_frame, text="⬇", command=lambda: self.move_selected_node(0, 20)).grid(row=1, column=1)
        tk.Button(move_frame, text="➡", command=lambda: self.move_selected_node(20, 0)).grid(row=1, column=2)

        # Botões de adicionar nó
        btn_add_node = tk.Button(control_frame, text="Add Node", command=self.add_node)
        btn_add_node.grid(row=0, column=1)

        btn_add_twin_branch = tk.Button(control_frame, text="Add Twin Branch", command=self.add_twin_branch)
        btn_add_twin_branch.grid(row=0, column=2)

        btn_edit_node = tk.Button(control_frame, text="Edit Node", command=self.open_node_editor)
        btn_edit_node.grid(row=0, column=3)

        btn_delete_node = tk.Button(control_frame, text="Delete Node", command=self.delete_node)
        btn_delete_node.grid(row=0, column=4)

        # Botões de salvar e carregar
        btn_save_tree = tk.Button(control_frame, text="Save Tree", command=self.save_tree)
        btn_save_tree.grid(row=0, column=5)

        btn_load_tree = tk.Button(control_frame, text="Load Tree", command=self.load_tree)
        btn_load_tree.grid(row=0, column=6)

        # Campo e botão de pesquisa
        search_frame = tk.Frame(control_frame)
        search_frame.grid(row=1, column=0, columnspan=7, pady=5)

        self.search_entry = tk.Entry(search_frame, width=40)
        self.search_entry.grid(row=0, column=0, padx=5)

        search_button = tk.Button(search_frame, text="Search", command=self.search_keyword)
        search_button.grid(row=0, column=1, padx=5)

    def move_selected_node(self, dx, dy):
        if self.selected_node:
            self.selected_node.x += dx
            self.selected_node.y += dy
            self.draw_tree()

    def add_node(self):
        if self.selected_node or not self.nodes:
            title = simpledialog.askstring("Add Node", "Enter title for the new node:")
            if title:
                new_node = TreeNode(title, x=self.selected_node.x + 100 if self.selected_node else 300,
                                    y=self.selected_node.y + 100 if self.selected_node else 100)
                if self.selected_node:
                    self.selected_node.add_child(new_node)
                else:
                    self.nodes.append(new_node)
                self.nodes.append(new_node)
                self.draw_tree()

    def add_twin_branch(self):
        if self.selected_node or not self.nodes:
            title = simpledialog.askstring("Add Twin Branch", "Enter title for the twin branch:")
            if title:
                twin_node = TreeNode(title, x=self.selected_node.x + 100 if self.selected_node else 300,
                                     y=self.selected_node.y if self.selected_node else 100)
                if self.selected_node:
                    self.selected_node.add_child(twin_node)
                else:
                    self.nodes.append(twin_node)
                self.nodes.append(twin_node)
                self.draw_tree()

    def draw_tree(self):
        self.canvas.delete("all")
        self.node_ids.clear()
        self.line_ids.clear()

        for node in self.nodes:
            self.draw_node(node)
            for child in node.children:
                self.draw_node(child)
                self.draw_line(node, child)

        self.canvas.update_idletasks()

    def draw_node(self, node):
        x, y = node.x, node.y
        node_id = self.canvas.create_oval(x-20, y-20, x+20, y+20, fill=self.get_color_based_on_priority(node.priority), tags="node")
        self.canvas.create_text(x, y-10, text=node.title, tags="node")
        self.canvas.create_text(x, y+10, text=f"P: {node.progress}%", tags="node")
        self.canvas.create_text(x, y+25, text=f"C: {len(node.comments)}", tags="node")
        self.node_ids[node] = node_id

    def draw_line(self, parent, child):
        x1, y1 = parent.x, parent.y
        x2, y2 = child.x, child.y
        line_id = self.canvas.create_line(x1, y1, x2, y2, tags="line")
        self.line_ids.append(line_id)

    def get_color_based_on_priority(self, priority):
        if priority < 33:
            return "#add8e6"
        elif priority < 66:
            return "#ffff00"
        else:
            return "#ff4500"

    def on_single_click(self, event):
        clicked_node = self.find_node_at(event.x, event.y)
        if clicked_node:
            self.selected_node = clicked_node
            self.dragging_node = clicked_node

    def on_double_click(self, event):
        clicked_node = self.find_node_at(event.x, event.y)
        if clicked_node:
            self.selected_node = clicked_node
            self.open_node_editor()

    def on_drag(self, event):
        if self.dragging_node:
            self.dragging_node.x = event.x
            self.dragging_node.y = event.y
            self.draw_tree()

    def on_drop(self, event):
        self.dragging_node = None

    def find_node_at(self, x, y):
        for node in self.nodes:
            if abs(node.x - x) < 20 and abs(node.y - y) < 20:
                return node
        return None

    def open_node_editor(self):
        if self.selected_node:
            editor = tk.Toplevel(self.root)
            editor.title("Edit Node")
            editor.geometry("500x700")

            tk.Label(editor, text="Node Title:").pack()
            title_entry = tk.Entry(editor)
            title_entry.insert(0, self.selected_node.title)
            title_entry.pack()

            tk.Label(editor, text="Node Text:").pack()
            text_field = tk.Text(editor, height=10, width=40)
            text_field.insert(tk.END, self.selected_node.text)
            text_field.pack()

            tk.Label(editor, text="People Involved (comma separated):").pack()
            people_entry = tk.Entry(editor)
            people_entry.insert(0, ", ".join(self.selected_node.people))
            people_entry.pack()

            tk.Label(editor, text="Priority:").pack()
            priority_slider = tk.Scale(editor, from_=0, to=100, orient=tk.HORIZONTAL, command=self.update_priority)
            priority_slider.set(self.selected_node.priority)
            priority_slider.pack()

            tk.Label(editor, text="Progress (%):").pack()
            progress_slider = tk.Scale(editor, from_=0, to=100, orient=tk.HORIZONTAL)
            progress_slider.set(self.selected_node.progress)
            progress_slider.pack()

            tk.Label(editor, text="Comments:").pack()
            comments_text = tk.Text(editor, height=5, width=40)
            comments_text.insert(tk.END, "\n".join(self.selected_node.comments))
            comments_text.pack()

            tk.Label(editor, text="Tags (comma separated):").pack()
            tags_entry = tk.Entry(editor)
            tags_entry.insert(0, ", ".join(self.selected_node.tags))
            tags_entry.pack()

            tk.Label(editor, text="Files:").pack()
            file_label = tk.Label(editor, text=", ".join(self.selected_node.files) if self.selected_node.files else "No files attached")
            file_label.pack()

            attach_file_button = tk.Button(editor, text="Attach File", command=lambda: self.attach_file(editor, file_label))
            attach_file_button.pack()

            open_file_button = tk.Button(editor, text="Open File", command=lambda: self.open_file())
            open_file_button.pack()

            tk.Button(editor, text="Save", command=lambda: self.save_node(editor, title_entry.get(), text_field.get("1.0", tk.END), people_entry.get(), priority_slider.get(), progress_slider.get(), comments_text.get("1.0", tk.END), tags_entry.get())).pack()
            tk.Button(editor, text="Cancel", command=editor.destroy).pack()

    def update_priority(self, value):
        if self.selected_node:
            self.selected_node.priority = int(value)
            self.draw_tree()

    def save_node(self, editor, title, text, people, priority, progress, comments, tags):
        if self.selected_node:
            self.selected_node.title = title
            self.selected_node.text = text
            self.selected_node.people = [p.strip() for p in people.split(",")]
            self.selected_node.priority = int(priority)
            self.selected_node.progress = int(progress)
            self.selected_node.comments = [c.strip() for c in comments.split("\n") if c.strip()]
            self.selected_node.tags = [t.strip() for t in tags.split(",") if t.strip()]
            editor.destroy()
            self.draw_tree()

    def attach_file(self, editor, file_label):
        file_path = filedialog.askopenfilename()
        if file_path:
            self.selected_node.files.append(file_path)
            file_label.config(text=", ".join(self.selected_node.files))

    def open_file(self):
        if self.selected_node.files:
            file_path = self.selected_node.files[0]
            if os.path.isfile(file_path):
                if os.name == 'nt':  # Windows
                    os.startfile(file_path)
                elif os.name == 'posix':  # macOS or Linux
                    subprocess.run(['xdg-open', file_path])
                else:
                    messagebox.showerror("Error", "Unsupported operating system")
            else:
                messagebox.showerror("Error", "File not found")

    def delete_node(self):
        if self.selected_node:
            if self.selected_node in self.nodes:
                self.nodes.remove(self.selected_node)
            for node in self.nodes:
                if self.selected_node in node.children:
                    node.children.remove(self.selected_node)
            self.selected_node = None
            self.draw_tree()

    def save_tree(self):
        filename = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])
        if filename:
            with open(filename, "w") as file:
                json.dump([node.to_dict() for node in self.nodes], file, indent=4)

    def load_tree(self):
        filename = filedialog.askopenfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])
        if filename:
            with open(filename, "r") as file:
                data = json.load(file)
                self.nodes = [TreeNode.from_dict(node_data) for node_data in data]
                self.draw_tree()

    def search_keyword(self):
        keyword = self.search_entry.get()
        results = [node for node in self.nodes if keyword.lower() in node.title.lower()]
        if results:
            result_text = "Search Results:\n"
            for result in results:
                result_text += f"Title: {result.title}, Priority: {result.priority}\n"
            messagebox.showinfo("Search Results", result_text)
        else:
            messagebox.showinfo("Search Results", "No matching nodes found.")

class TreeNode:
    def __init__(self, title, x, y, priority=0, progress=0):
        self.title = title
        self.x = x
        self.y = y
        self.priority = priority
        self.progress = progress
        self.children = []
        self.text = ""
        self.people = []
        self.comments = []
        self.tags = []
        self.files = []  # Lista para armazenar os caminhos dos arquivos

    def add_child(self, child):
        self.children.append(child)

    def to_dict(self):
        return {
            "title": self.title,
            "x": self.x,
            "y": self.y,
            "priority": self.priority,
            "progress": self.progress,
            "text": self.text,
            "people": self.people,
            "comments": self.comments,
            "tags": self.tags,
            "files": self.files,  # Adicionado ao dict
            "children": [child.to_dict() for child in self.children]
        }

    @classmethod
    def from_dict(cls, data):
        node = cls(data["title"], data["x"], data["y"], data["priority"], data.get("progress", 0))
        node.text = data.get("text", "")
        node.people = data.get("people", [])
        node.comments = data.get("comments", [])
        node.tags = data.get("tags", [])
        node.files = data.get("files", [])  # Carregando arquivos do dict
        node.children = [cls.from_dict(child) for child in data.get("children", [])]
        return node

if __name__ == "__main__":
    root = tk.Tk()
    app = TreeApp(root)
    root.mainloop()
