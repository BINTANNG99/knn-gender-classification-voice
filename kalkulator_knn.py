import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
from math import sqrt

class EuclideanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hitung Jarak Euclidean Lengkap (X_training vs Y_testing)")
        self.X_train = None
        self.y_test = None
        self.build_gui()

    def build_gui(self):
        frame = ttk.Frame(self.root, padding=15)
        frame.grid(row=0, column=0)

        # Upload file
        ttk.Label(frame, text="Upload X_training:").grid(row=0, column=0, sticky="W")
        ttk.Button(frame, text="Browse", command=self.upload_x_train).grid(row=0, column=1)

        ttk.Label(frame, text="Upload Y_testing:").grid(row=1, column=0, sticky="W")
        ttk.Button(frame, text="Browse", command=self.upload_y_test).grid(row=1, column=1)

        # Tombol hitung
        ttk.Button(frame, text="Hitung Jarak", command=self.calculate_distances).grid(row=2, column=1, pady=10)

        # Output
        self.output = tk.Text(frame, width=100, height=35)
        self.output.grid(row=3, column=0, columnspan=2, pady=10)

    def upload_x_train(self):
        path = filedialog.askopenfilename(filetypes=[("CSV/Excel files", "*.csv *.xlsx")])
        if path:
            df = pd.read_csv(path) if path.endswith('.csv') else pd.read_excel(path)
            self.X_train = df.values
            messagebox.showinfo("Sukses", f"X_training dimuat: {self.X_train.shape[0]} baris.")

    def upload_y_test(self):
        path = filedialog.askopenfilename(filetypes=[("CSV/Excel files", "*.csv *.xlsx")])
        if path:
            df = pd.read_csv(path) if path.endswith('.csv') else pd.read_excel(path)
            self.y_test = df.values
            messagebox.showinfo("Sukses", f"Y_testing dimuat: {self.y_test.shape[0]} baris.")

    def calculate_distances(self):
        if self.X_train is None or self.y_test is None:
            messagebox.showerror("Error", "Harap upload X_training dan Y_testing terlebih dahulu.")
            return

        if self.X_train.shape[1] != self.y_test.shape[1]:
            messagebox.showerror("Error", "Jumlah kolom fitur harus sama.")
            return

        self.output.delete("1.0", tk.END)

        for idx_x, x_row in enumerate(self.X_train):
            for idx_y, y_row in enumerate(self.y_test):
                self.output.insert(tk.END, f"X[{idx_x}] = {x_row.tolist()}\n")
                self.output.insert(tk.END, f"Y[{idx_y}] = {y_row.tolist()}\n")

                diffs = [(a - b) for a, b in zip(x_row, y_row)]
                squared = [(a - b)**2 for a, b in zip(x_row, y_row)]

                # Langkah-langkah
                diff_str = " + ".join([f"({a:.3f} - {b:.3f})²" for a, b in zip(x_row, y_row)])
                squared_str = " + ".join([f"{s:.3f}" for s in squared])
                sum_sq = sum(squared)
                distance = sqrt(sum_sq)

                self.output.insert(tk.END, f"Langkah:\n")
                self.output.insert(tk.END, f"= √({diff_str})\n")
                self.output.insert(tk.END, f"= √({squared_str})\n")
                self.output.insert(tk.END, f"= √({sum_sq:.4f})\n")
                self.output.insert(tk.END, f"= {distance:.4f}\n")
                self.output.insert(tk.END, "-" * 80 + "\n")

# Jalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = EuclideanApp(root)
    root.mainloop()
