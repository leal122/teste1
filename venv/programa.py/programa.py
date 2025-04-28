import tkinter as tk
from tkinter import simpledialog, filedialog, messagebox
import json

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

        btn_add_node = tk.Button(control_frame, text="Add Node", command=self.add_node)
        btn_add_node.grid(row=0, column=0)

        btn_add_twin_branch = tk.Button(control_frame, text="Add Twin Branch", command=self.add_twin_branch)
        btn_add_twin_branch.grid(row=0, column=1)

        btn_edit_node = tk.Button(control_frame, text="Edit Node", command=self.open_node_editor)
        btn_edit_node.grid(row=0, column=2)

        # Botões de salvar e carregar
        btn_save_tree = tk.Button(control_frame, text="Save Tree", command=self.save_tree)
        btn_save_tree.grid(row=0, column=3)

        btn_load_tree = tk.Button(control_frame, text="Load Tree", command=self.load_tree)
        btn_load_tree.grid(row=0, column=4)

    def add_node(self):
        if self.selected_node:
            title = simpledialog.askstring("Add Node", "Enter title for the new node:")
            if title:
                new_node = TreeNode(title, x=self.selected_node.x + 100, y=self.selected_node.y + 100)
                self.selected_node.add_child(new_node)
                self.nodes.append(new_node)
                self.draw_tree()

    def add_twin_branch(self):
        if self.selected_node:
            title = simpledialog.askstring("Add Twin Branch", "Enter title for the twin branch:")
            if title:
                # Cria o nó gêmeo ao lado do nó selecionado
                twin_node = TreeNode(title, x=self.selected_node.x + 100, y=self.selected_node.y)
                self.selected_node.add_child(twin_node)
                self.nodes.append(twin_node)
                self.draw_tree()

    def draw_tree(self):
        self.canvas.delete("all")
        for node in self.nodes:
            x, y = node.x, node.y
            node_id = self.canvas.create_oval(x-20, y-20, x+20, y+20, fill=self.get_color_based_on_priority(node.priority), tags="node")
            self.canvas.create_text(x, y, text=node.title, tags="node")
            node.canvas_id = node_id
            if node.children:
                for child in node.children:
                    self.canvas.create_line(x, y, child.x, child.y)
        self.canvas.update()

    def get_color_based_on_priority(self, priority):
        # Muda a cor do nó com base na prioridade
        if priority < 33:
            return "#add8e6"  # Azul claro para baixa prioridade
        elif priority < 66:
            return "#ffff00"  # Amarelo para prioridade média
        else:
            return "#ff4500"  # Laranja/Vermelho para alta prioridade

    def on_single_click(self, event):
        # Selecionar o nó com um clique
        clicked_node = self.find_node_at(event.x, event.y)
        if clicked_node:
            self.selected_node = clicked_node
            self.dragging_node = clicked_node

    def on_double_click(self, event):
        # Duplo clique abre o editor de nó
        clicked_node = self.find_node_at(event.x, event.y)
        if clicked_node:
            self.selected_node = clicked_node
            self.open_node_editor()

    def on_drag(self, event):
        # Movimentar o nó enquanto arrasta
        if self.dragging_node:
            self.dragging_node.x = event.x
            self.dragging_node.y = event.y
            self.draw_tree()

    def on_drop(self, event):
        # Soltar o nó depois de arrastar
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
            editor.geometry("400x600")

            # Title Entry
            tk.Label(editor, text="Node Title:").pack()
            title_entry = tk.Entry(editor)
            title_entry.insert(0, self.selected_node.title)
            title_entry.pack()

            # Large Text Field
            tk.Label(editor, text="Node Text:").pack()
            text_field = tk.Text(editor, height=10, width=40)
            text_field.insert(tk.END, self.selected_node.text)
            text_field.pack()

            # Priority Slider
            tk.Label(editor, text="Priority:").pack()
            priority_slider = tk.Scale(editor, from_=0, to=100, orient="horizontal", command=self.update_priority)
            priority_slider.set(self.selected_node.priority)
            priority_slider.pack()

            # Progress Slider
            tk.Label(editor, text="Progress:").pack()
            progress_slider = tk.Scale(editor, from_=0, to=100, orient="horizontal", command=self.update_progress)
            progress_slider.set(self.selected_node.progress)
            progress_slider.pack()

            # File Attachment Button
            attach_button = tk.Button(editor, text="Attach File", command=self.attach_file)
            attach_button.pack()

            # Comment Button
            comment_button = tk.Button(editor, text="Add/Edit Comment", command=self.show_comment_balloon)
            comment_button.pack()

            # Comment Count Indicator
            comment_count = len(self.selected_node.comments)
            comment_indicator = tk.Label(editor, text=f"Comments: {comment_count}", fg="red" if comment_count > 0 else "black")
            comment_indicator.pack()

            # Adicionando botões no editor
            buttons_frame = tk.Frame(editor)
            buttons_frame.pack(side=tk.BOTTOM, fill=tk.X)

            save_button = tk.Button(buttons_frame, text="Save", command=lambda: self.save_node_changes(title_entry, text_field, priority_slider, progress_slider))
            save_button.pack(side=tk.RIGHT)

            cancel_button = tk.Button(buttons_frame, text="Cancel", command=editor.destroy)
            cancel_button.pack(side=tk.LEFT)

    def save_node_changes(self, title_entry, text_field, priority_slider, progress_slider):
        self.selected_node.title = title_entry.get()
        self.selected_node.text = text_field.get("1.0", tk.END).strip()
        self.selected_node.priority = priority_slider.get()
        self.selected_node.progress = progress_slider.get()
        self.draw_tree()

    def attach_file(self):
        # Anexar um arquivo ao nó
        file_path = filedialog.askopenfilename()
        if file_path:
            self.selected_node.files.append(file_path)

    def show_comment_balloon(self):
        # Exibir e editar comentários em um balão
        balloon = tk.Toplevel(self.root)
        balloon.title("Edit Comment")
        balloon.geometry("300x300")

        tk.Label(balloon, text="Comments:").pack()

        comment_list = tk.Listbox(balloon)
        for comment in self.selected_node.comments:
            comment_list.insert(tk.END, comment)
        comment_list.pack(fill=tk.BOTH, expand=True)

        def edit_comment():
            selected_comment_index = comment_list.curselection()
            if selected_comment_index:
                old_comment = comment_list.get(selected_comment_index)
                new_comment = simpledialog.askstring("Edit Comment", "Edit comment:", initialvalue=old_comment)
                if new_comment:
                    self.selected_node.comments[selected_comment_index[0]] = new_comment
                    comment_list.delete(selected_comment_index)
                    comment_list.insert(selected_comment_index, new_comment)

        def add_comment():
            new_comment = simpledialog.askstring("Add Comment", "Enter your comment:")
            if new_comment:
                self.selected_node.comments.append(new_comment)
                comment_list.insert(tk.END, new_comment)

        def close_balloon():
            balloon.destroy()

        edit_button = tk.Button(balloon, text="Edit Comment", command=edit_comment)
        edit_button.pack()

        add_button = tk.Button(balloon, text="Add Comment", command=add_comment)
        add_button.pack()

        close_button = tk.Button(balloon, text="Close", command=close_balloon)
        close_button.pack()

    def update_priority(self, value):
        self.selected_node.priority = int(value)
        self.draw_tree()

    def update_progress(self, value):
        self.selected_node.progress = int(value)
        self.draw_tree()

    def save_tree(self):
        tree_data = [node.to_dict() for node in self.nodes]
        file_path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])
        if file_path:
            with open(file_path, 'w') as f:
                json.dump(tree_data, f, indent=4)
            messagebox.showinfo("Save Tree", "Tree saved successfully.")

    def load_tree(self):
        file_path = filedialog.askopenfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])
        if file_path:
            with open(file_path, 'r') as f:
                tree_data = json.load(f)
            self.nodes = [TreeNode.from_dict(node_data) for node_data in tree_data]
            self.draw_tree()

class TreeNode:
    def __init__(self, title, x=0, y=0, priority=50, progress=0):
        self.title = title
        self.x = x
        self.y = y
        self.priority = priority
        self.progress = progress
        self.children = []
        self.canvas_id = None
        self.text = ""
        self.files = []
        self.comments = []

    def add_child(self, child_node):
        self.children.append(child_node)

    def to_dict(self):
        return {
            "title": self.title,
            "x": self.x,
            "y": self.y,
            "priority": self.priority,
            "progress": self.progress,
            "children": [child.to_dict() for child in self.children],
            "text": self.text,
            "files": self.files,
            "comments": self.comments
        }

    @classmethod
    def from_dict(cls, data):
        node = cls(data["title"], data["x"], data["y"], data["priority"], data["progress"])
        node.text = data.get("text", "")
        node.files = data.get("files", [])
        node.comments = data.get("comments", [])
        node.children = [cls.from_dict(child_data) for child_data in data.get("children", [])]
        return node

if __name__ == "__main__":
    root = tk.Tk()
    app = TreeApp(root)
    root.mainloop()
