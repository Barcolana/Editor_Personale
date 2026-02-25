import tkinter as tk
from tkinter import filedialog, messagebox
from reportlab.lib.pagesizes import A5 # type: ignore
from reportlab.pdfgen import canvas # type: ignore
from reportlab.lib.units import cm # type: ignore

def salva_testo():
    path = filedialog.asksaveasfilename(defaultextension=".txt")
    if path:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text_area.get("1.0", tk.END))
        messagebox.showinfo("Salvato", "File salvato correttamente.")

def esporta_pdf():
    path = filedialog.asksaveasfilename(defaultextension=".pdf")
    if not path:
        return

    testo = text_area.get("1.0", tk.END).split("\n")
    c = canvas.Canvas(path, pagesize=A5)
    c.setFont("Times-Roman", 12)

    sommario = []
    y = A5[1] - 2*cm

    for riga in testo:
        if riga.startswith("# "):
            titolo = riga[2:].strip()
            sommario.append(titolo)
            c.setFont("Times-Bold", 14)
            c.drawString(2*cm, y, titolo)
            c.setFont("Times-Roman", 12)
        elif riga.startswith("[img:"):
            img_path = riga[5:-1]
            try:
                c.drawImage(img_path, 2*cm, y-5*cm, width=8*cm, height=5*cm)
                y -= 5.5*cm
            except:
                c.drawString(2*cm, y, "[Immagine non trovata]")
        else:
            c.drawString(2*cm, y, riga)
        y -= 14
        if y < 2*cm:
            c.showPage()
            y = A5[1] - 2*cm
            c.setFont("Times-Roman", 12)

    # Sommario
    c.showPage()
    c.setFont("Times-Bold", 16)
    c.drawString(2*cm, A5[1] - 2*cm, "Sommario")
    c.setFont("Times-Roman", 12)
    y = A5[1] - 3*cm
    for i, titolo in enumerate(sommario, 1):
        c.drawString(2*cm, y, f"{i}. {titolo}")
        y -= 14

    c.save()
    messagebox.showinfo("PDF creato", "PDF esportato con successo.")

def inserisci_immagine():
    path = filedialog.askopenfilename(filetypes=[("Immagini", "*.jpg *.png")])
    if path:
        text_area.insert(tk.INSERT, f"[img:{path}]\n")

def apri_file():
    path = filedialog.askopenfilename(filetypes=[("File di testo", "*.txt")])
    if path:
        with open(path, "r", encoding="utf-8") as f:
            contenuto = f.read()
        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END, contenuto)
        messagebox.showinfo("Caricato", "File importato correttamente.")

# GUI
root = tk.Tk()
root.title("Editor Libretto A5")

text_area = tk.Text(root, wrap="word", font=("Times New Roman", 12), width=60, height=30)
text_area.pack(padx=10, pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="Apri file .txt", command=apri_file).pack(side="left", padx=5)
tk.Button(frame, text="Salva .txt", command=salva_testo).pack(side="left", padx=5)
tk.Button(frame, text="Esporta PDF", command=esporta_pdf).pack(side="left", padx=5)
tk.Button(frame, text="Inserisci Immagine", command=inserisci_immagine).pack(side="left", padx=5)

root.mainloop()
