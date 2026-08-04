import os
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


APP_NAME = "STEP to STL Converter"
FREECAD_CANDIDATES = [
    "/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd",
    os.path.expanduser("~/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd"),
    "/Applications/FreeCAD.app/Contents/MacOS/FreeCADCmd",
    os.path.expanduser("~/Applications/FreeCAD.app/Contents/MacOS/FreeCADCmd"),
]
QUALITY = {
    "Draft (fast)": (0.50, 0.50),
    "Standard": (0.10, 0.30),
    "Fine (large STL)": (0.03, 0.15),
}


class ConverterApp(object):
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("700x480")
        self.root.minsize(600, 400)
        self.files = []
        self.output_dir = tk.StringVar(value=os.path.expanduser("~/Desktop"))
        self.quality = tk.StringVar(value="Standard")
        self.status = tk.StringVar(value="Add one or more STEP files to begin.")
        self._build()
        self._add_paths(sys.argv[1:])

    def _build(self):
        frame = ttk.Frame(self.root, padding=18)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="STEP to STL Converter", font=("Helvetica", 22, "bold")).pack(anchor="w")
        ttk.Label(frame, text="Convert .step and .stp CAD models using FreeCAD.").pack(anchor="w", pady=(2, 14))

        list_frame = ttk.Frame(frame)
        list_frame.pack(fill="both", expand=True)
        self.file_list = tk.Listbox(list_frame, selectmode=tk.EXTENDED, height=10)
        self.file_list.pack(side="left", fill="both", expand=True)
        scroll = ttk.Scrollbar(list_frame, orient="vertical", command=self.file_list.yview)
        scroll.pack(side="right", fill="y")
        self.file_list.configure(yscrollcommand=scroll.set)

        buttons = ttk.Frame(frame)
        buttons.pack(fill="x", pady=(10, 14))
        ttk.Button(buttons, text="Add STEP Files…", command=self.choose_files).pack(side="left")
        ttk.Button(buttons, text="Remove Selected", command=self.remove_selected).pack(side="left", padx=8)
        ttk.Button(buttons, text="Clear", command=self.clear_files).pack(side="left")

        options = ttk.Frame(frame)
        options.pack(fill="x")
        ttk.Label(options, text="Mesh quality:").grid(row=0, column=0, sticky="w", pady=4)
        ttk.OptionMenu(options, self.quality, self.quality.get(), *QUALITY.keys()).grid(row=0, column=1, sticky="w", padx=(10, 20))
        ttk.Label(options, text="Output folder:").grid(row=1, column=0, sticky="w", pady=4)
        ttk.Entry(options, textvariable=self.output_dir).grid(row=1, column=1, sticky="ew", padx=(10, 8))
        ttk.Button(options, text="Choose…", command=self.choose_output).grid(row=1, column=2)
        options.columnconfigure(1, weight=1)

        footer = ttk.Frame(frame)
        footer.pack(fill="x", pady=(16, 0))
        ttk.Label(footer, textvariable=self.status).pack(side="left", fill="x", expand=True)
        self.convert_button = ttk.Button(footer, text="Convert to STL", command=self.start_conversion)
        self.convert_button.pack(side="right")

    def choose_files(self):
        paths = filedialog.askopenfilenames(
            title="Choose STEP files",
            filetypes=[("STEP models", "*.step *.stp"), ("All files", "*")],
        )
        self._add_paths(paths)

    def _add_paths(self, paths):
        for path in paths:
            path = os.path.abspath(path)
            if os.path.isfile(path) and path.lower().endswith((".step", ".stp")) and path not in self.files:
                self.files.append(path)
                self.file_list.insert(tk.END, path)
        if self.files:
            self.status.set("{} file(s) ready.".format(len(self.files)))

    def remove_selected(self):
        for index in reversed(self.file_list.curselection()):
            self.file_list.delete(index)
            del self.files[index]
        self.status.set("{} file(s) ready.".format(len(self.files)))

    def clear_files(self):
        self.files = []
        self.file_list.delete(0, tk.END)
        self.status.set("Add one or more STEP files to begin.")

    def choose_output(self):
        path = filedialog.askdirectory(initialdir=self.output_dir.get())
        if path:
            self.output_dir.set(path)

    def _freecad(self):
        for path in FREECAD_CANDIDATES:
            if os.path.isfile(path) and os.access(path, os.X_OK):
                return path
        return None

    def start_conversion(self):
        if not self.files:
            messagebox.showwarning(APP_NAME, "Please add at least one STEP file.")
            return
        freecad = self._freecad()
        if not freecad:
            messagebox.showerror(
                APP_NAME,
                "FreeCAD was not found. Open the downloaded DMG and drag FreeCAD into the Applications folder, then try again.",
            )
            return
        destination = os.path.abspath(os.path.expanduser(self.output_dir.get()))
        if not os.path.isdir(destination):
            messagebox.showerror(APP_NAME, "Please choose a valid output folder.")
            return
        self.convert_button.configure(state="disabled")
        self.status.set("Converting…")
        threading.Thread(target=self._convert_all, args=(freecad, destination), daemon=True).start()

    def _convert_all(self, freecad, destination):
        backend = os.path.join(os.path.dirname(__file__), "freecad_convert.py")
        linear, angular = QUALITY[self.quality.get()]
        errors = []
        completed = 0
        for source in list(self.files):
            stem = os.path.splitext(os.path.basename(source))[0]
            output = os.path.join(destination, stem + ".stl")
            self.root.after(0, self.status.set, "Converting {}…".format(os.path.basename(source)))
            command = [freecad, backend]
            environment = os.environ.copy()
            environment.update({
                "STEP_TO_STL_SOURCE": source,
                "STEP_TO_STL_DESTINATION": output,
                "STEP_TO_STL_LINEAR": str(linear),
                "STEP_TO_STL_ANGULAR": str(angular),
            })
            result = subprocess.run(
                command,
                env=environment,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
            )
            if result.returncode == 0 and os.path.isfile(output):
                completed += 1
            else:
                errors.append("{}\n{}".format(os.path.basename(source), result.stdout[-1200:]))
        self.root.after(0, self._finished, completed, errors, destination)

    def _finished(self, completed, errors, destination):
        self.convert_button.configure(state="normal")
        self.status.set("Converted {} of {} file(s).".format(completed, len(self.files)))
        if errors:
            messagebox.showerror(APP_NAME, "Some files could not be converted:\n\n" + "\n\n".join(errors))
        else:
            if messagebox.askyesno(APP_NAME, "Conversion complete. Open the output folder?"):
                subprocess.Popen(["open", destination])


if __name__ == "__main__":
    root = tk.Tk()
    ConverterApp(root)
    root.mainloop()
