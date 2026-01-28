from tkinter import *
from subprocess import call

#liste de configuration de notre fenetre
fenetre = Tk()
fenetre.geometry("600x200")
fenetre.resizable(False, False)
fenetre.title("GESTION DES ACHATS")
fenetre.config(bg="gray")

#cette fonction nous permet d'acceder a la fenetre Achat
def achat():
    fenetre.destroy()
    call(["python", "Achat.py"])

#titre de notre projet
titre = Label(fenetre, text="GESTION DES ACHATS", relief=SUNKEN, bg="#483D8B", font=("Sans Serif", 25), foreground="white")
titre.place(x=0, y=0, width=600)

#liste de bouton
achat = Button(fenetre, text="ACHATS", bg="#483D8B", foreground="white", font=("Sans serif", 25), command=achat)
achat.place(x=130, y=100, width=180, height=50)
vente = Button(fenetre, text="VENTES", bg="#483D8B", foreground="white", font=("Sans serif", 25), command="")
vente.place(x=310, y=100, width=180, height=50)

#execution principale
if __name__ == "__main__":
    fenetre.mainloop()





