from tkinter import *
from tkinter import ttk
import sqlite3
from subprocess import call
from tkinter import messagebox

#on cree notre fenetre
fenetre = Tk()
fenetre.geometry("1350x720")
fenetre.resizable(False, False)
fenetre.title("MENU ACHATS")
fenetre.config(bg="gray")

# cette fonction enregistre les informations de l'utilisateur
def enregistrer():
    matricule = input_matricule.get()
    fournisseur = input_fournisseur.get()
    telephone = input_telephone.get()
    produit = select.get()
    prix = input_prix.get()
    quantiter = input_quantite.get()
    connecte = sqlite3.connect("Gestion_achat.db")
    curseur = connecte.cursor()
    try:
        element_liste = (matricule, fournisseur, telephone, produit, prix, quantiter)
        curseur.execute("INSERT INTO users_achat VALUES(?,?,?,?,?,?)", element_liste)
        connecte.commit()
        connecte.close()
        messagebox.showinfo("Infos", "Element ajouté avec succès")
        fenetre.destroy()
        call(["python", "Achat.py"])
    except AttributeError:
        print("e")

#cette fonction permet de modifier les elments de la liste
def modifier():
    matricule = input_matricule.get()
    fournisseur = input_fournisseur.get()
    telephone = input_telephone.get()
    produit = select.get()
    prix = input_prix.get()
    quantiter = input_quantite.get()
    connecte = sqlite3.connect("Gestion_achat.db")
    curseur = connecte.cursor()
    try:
        element_liste = (fournisseur, telephone, produit, prix, quantiter, matricule)
        curseur.execute("UPDATE users_achat SET fournisseur=?, telephone=?, produit=?, prix=?, quantiter=? WHERE code_achat=?", element_liste)
        connecte.commit()
        connecte.close()
        messagebox.showinfo("Infos", "Element modifier avec succès")
        fenetre.destroy()
        call(["python", "Achat.py"])
    except AttributeError:
        print("e")


#cette fonction nous permet de supprimer un element de liste
def supprimer():
    matricule = input_matricule.get()
    connecte = sqlite3.connect("Gestion_achat.db")
    curseur = connecte.cursor()
    try:
        curseur.execute("DELETE FROM users_achat WHERE code_achat = ?", (matricule,))
        connecte.commit()
        connecte.close()
        messagebox.showinfo("Infos", "Element supprimer avec succès")
        fenetre.destroy()
        call(["python", "Achat.py"])
    except AttributeError:
        print("e")

#cette fonction nous permet de revenir au menu intial
def retour():
    fenetre.destroy()
    call(["python", "Principale.py"])


#titre de notre application
label = Label(fenetre, text="GESTION DES ACHATS", bg="#483D8B", foreground="white", relief=SUNKEN, font=("Sans serif", 25))
label.place(x=0, y=0, width=1350, height=120)

#label et champ de texte de notre matricule
label1= Label(fenetre, text="MATRICULE", foreground="white", font=("Sans serif", 18), bg="gray")
label1.place(x=60, y=150)
input_matricule = Entry(fenetre, font=("Arial", 19))
input_matricule.place(x=250, y=150, width=180, height=30)

#label et champ de texte de notre fournisseur
label2= Label(fenetre, text="FOURNISSEUR", foreground="white", font=("Sans serif", 18), bg="gray")
label2.place(x=60, y=200)
input_fournisseur = Entry(fenetre, font=("Arial", 19))
input_fournisseur.place(x=250, y=200, width=300, height=30)

#label et champ de texte du numero de telephone
label3= Label(fenetre, text="TELEPHONE", foreground="white", font=("Sans serif", 18), bg="gray")
label3.place(x=60, y=250)
input_telephone = Entry(fenetre, font=("Arial", 19))
input_telephone.place(x=250, y=250, width=300, height=30)

#label et champ de texte de notre produit
label4= Label(fenetre, text="PRODUIT", foreground="white", font=("Sans serif", 18), bg="gray")
label4.place(x=620, y=150)
select = ttk.Combobox(fenetre, font=("Arial", 12))
select['values'] = ['IPHONE 12', 'IPHONE 11', 'GALAXY', 'S22', 'S10', 'NOKIA', 'LG', 'ITEL']
select.place(x=740, y=150, width=150, height=30)

#label et champ de texte du prix
label5= Label(fenetre, text="PRIX", foreground="white", font=("Sans serif", 18), bg="gray")
label5.place(x=650, y=200)
input_prix = Entry(fenetre, font=("Arial", 19))
input_prix.place(x=740, y=200, width=150, height=30)

#label et champ de texte de la quantite
label6= Label(fenetre, text="QUANTITE", foreground="white", font=("Sans serif", 18), bg="gray")
label6.place(x=600, y=250)
input_quantite = Entry(fenetre, font=("Arial", 19))
input_quantite.place(x=740, y=250, width=150, height=30)

#boutton pour enregsitrer
btn_enregistrer = Button(fenetre, foreground="white", font=("Arial", 16), bg="#483D8B", text="Enregistrer", command=enregistrer)
btn_enregistrer.place(x=1050, y=148, width=150, height=35)

#boutton pour modifier
btn_modifier = Button(fenetre, foreground="white", font=("Arial", 16), bg="#483D8B", text="Modifier", command=modifier)
btn_modifier.place(x=1050, y=198, width=150, height=35)

#boutton pour supprimer
btn_supprimer = Button(fenetre, foreground="white", font=("Arial", 16), bg="#483D8B", text="Supprimer", command=supprimer)
btn_supprimer.place(x=1050, y=248, width=150, height=35)

#boutton pour pour revenir a la fenetre precedente
btn_retour = Button(fenetre, foreground="white", font=("Arial", 16), bg="red", text="Retour", command=retour)
btn_retour.place(x=1240, y=248, width=100, height=35)

#notre table
table = ttk.Treeview(fenetre, columns= (1, 2, 3, 4, 5, 6), show="headings")
table.place(x=0, y=310, width=1350, height=410)
table.heading(1, text="CODE_ACHAT");table.heading(2, text="FOUNISSEUR");table.heading(3, text="TELEPHONE")
table.heading(4, text="PRODUIT");table.heading(5, text="PRIX");table.heading(6, text="QUANTITE")
table.column(1, width=100);table.column(2, width=100);table.column(3, width=100);table.column(4, width=100);table.column(5, width=100)
table.column(6, width=100)

#on parcours tout les elements de la base de donne puis on l'lintroduit dans un tableau
connecte = sqlite3.connect("Gestion_achat.db")
curseur = connecte.cursor()
liste_colone = curseur.execute("SELECT * FROM users_achat")
for colone in liste_colone:
    table.insert("", END, value =colone)
connecte.commit()
connecte.close()

#execution principale
if __name__ == "__main__":
    fenetre.mainloop()