from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename
W = Tk()
W.title("FILE EDITOR")
W.geometry("600x500")
W.rowconfigure(0,minsize=800, weight=1)
W.columnconfigure(0,minsize=800, weight=1)
def OP():
    FP = askopenfilename(
        filetypes=[("TEXT FILES", "*.txt"), ("ALL FILES", "*.*")]
    )
    if not FP:
        return
    TE.delete(1.0, END)
    with open(FP, "r") as IF:
        T = IF.read()
        TE.insert(END, T)
    W.title(f"FILE EDITOR - {FP}")
def SV():
    FP = asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("TEXT FILES", "*.txt"), ("ALL FILES", "*.*")],
    )
    if not FP:
        return
    with open(FP, "W") as OF:
        T = TE.get(1.0, END)
        OF.write(T)
    W.title(f"FILE EDITOR - {FP}")
TE = Text(W)
FB=Frame(W,relief=RAISED, bd=2)
B1=Button(FB,text="OPEN", command=OP)
B2=Button(FB,text="SAVE AS", command=SV)
B1.grid(row=0,column=0,sticky="ew", padx=5, pady=5)
B2.grid(row=1,column=0,sticky="ew", padx=5)
FB.grid(row=0,column=0, sticky="ns")
TE.grid(row=0,column=1, sticky="nsew")
W.mainloop()