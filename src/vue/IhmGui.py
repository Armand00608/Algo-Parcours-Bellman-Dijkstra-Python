# -*- coding: utf-8 -*-
"""
IHM GUI (Interface Graphique) pour Bellman-Ford et Dijkstra.
Utilise Tkinter et ttk.Treeview pour afficher les résultats de manière tabulaire.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog

class IhmGui:
    """Interface graphique en Tkinter pour Bellman-Ford et Dijkstra."""

    def __init__(self, controleur):
        self.__controleur = controleur
        self.root = tk.Tk()
        self.root.title("Parcours de graphes : Bellman-Ford / Dijkstra")
        self.root.geometry("800x600")
        
        # Configuration du style
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview.Heading", font=("Helvetica", 10, "bold"))
        style.configure("Treeview", font=("Helvetica", 10), rowheight=25)

        self._creer_widgets()

    def _creer_widgets(self):
        # Création de la barre de menu
        menubar = tk.Menu(self.root)
        menu_fichier = tk.Menu(menubar, tearoff=0)
        menu_fichier.add_command(label="Ouvrir un Graphe", command=self.charger_fichier)
        menu_fichier.add_separator()
        menu_fichier.add_command(label="Quitter", command=self.root.destroy)
        menubar.add_cascade(label="Fichier", menu=menu_fichier)
        self.root.config(menu=menubar)

        # Cadre supérieur (Contrôles)
        frame_controls = tk.Frame(self.root, pady=10)
        frame_controls.pack(fill=tk.X, padx=10)

        tk.Label(frame_controls, text="Sommet de départ :").pack(side=tk.LEFT, padx=5)
        
        # Menu déroulant pour le sommet de départ
        self.combo_depart = ttk.Combobox(frame_controls, state="readonly", width=10)
        self.combo_depart.pack(side=tk.LEFT, padx=5)
        self.rafraichir_sommets()
        
        # Boutons d'action
        btn_bellman = tk.Button(frame_controls, text="Lancer Bellman-Ford", command=self.lancer_bellman_ford, bg="#e0e0e0")
        btn_bellman.pack(side=tk.LEFT, padx=5)
        
        btn_dijkstra = tk.Button(frame_controls, text="Lancer Dijkstra", command=self.lancer_dijkstra, bg="#e0e0e0")
        btn_dijkstra.pack(side=tk.LEFT, padx=5)
        
        btn_graphe = tk.Button(frame_controls, text="Afficher le graphe", command=self.afficher_graphe, bg="#e0e0e0")
        btn_graphe.pack(side=tk.LEFT, padx=5)
        
        # Cadre principal (Résultats)
        self.frame_result = tk.LabelFrame(self.root, text="Résultats", padx=10, pady=10)
        self.frame_result.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Création initiale d'un Treeview vide (sera recréé lors de l'exécution)
        self.tree = ttk.Treeview(self.frame_result)
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Barre de défilement pour le Treeview
        scrollbar = ttk.Scrollbar(self.frame_result, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)

    def charger_fichier(self):
        filename = filedialog.askopenfilename(
            title="Sélectionner un fichier de graphe",
            filetypes=[("Fichiers texte", "*.txt"), ("Tous les fichiers", "*.*")]
        )
        if filename:
            try:
                self.__controleur.charger_fichier(filename)
                self.rafraichir_sommets()
                self.tree.delete(*self.tree.get_children())
                messagebox.showinfo("Succès", "Graphe chargé avec succès.")
            except Exception as e:
                messagebox.showerror("Erreur", f"Erreur lors du chargement : {e}")

    def rafraichir_sommets(self):
        """Met à jour la liste des sommets dans la liste déroulante."""
        sommets = self.__controleur.getSommets()
        noms = [s.getNom() for s in sommets]
        self.combo_depart['values'] = noms
        if noms:
            self.combo_depart.current(0)

    def lancer_bellman_ford(self):
        depart = self.combo_depart.get()
        if not depart:
            messagebox.showwarning("Attention", "Veuillez sélectionner un sommet de départ.")
            return
            
        bf = self.__controleur.run_bellman_ford(depart)
        if bf is None:
            messagebox.showerror("Erreur", "Impossible de lancer Bellman-Ford (sommet inconnu ou erreur).")
            return
            
        self._afficher_tableau_algorithme(bf, "Bellman-Ford")

    def lancer_dijkstra(self):
        depart = self.combo_depart.get()
        if not depart:
            messagebox.showwarning("Attention", "Veuillez sélectionner un sommet de départ.")
            return
            
        dij = self.__controleur.run_dijkstra(depart)
        if dij is None:
            messagebox.showerror("Erreur", "Impossible de lancer Dijkstra (sommet inconnu ou erreur).")
            return
            
        self._afficher_tableau_algorithme(dij, "Dijkstra")

    def afficher_graphe(self):
        try:
            sommets = self.__controleur.getSommets()
            arcs = self.__controleur.getArcs()
            
            noms_sommets = ", ".join(s.getNom() for s in sommets)
            lignes_arcs = "\n".join(f"  {a}" for a in arcs)
            
            texte = f"Sommets:\n{noms_sommets}\n\nArcs:\n{lignes_arcs}"
            messagebox.showinfo("Graphe chargé", texte)
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def _afficher_tableau_algorithme(self, algo_instance, nom_algo):
        """Met à jour le Treeview avec les résultats de l'algorithme."""
        self.frame_result.config(text=f"Résultats - Algorithme de {nom_algo}")
        
        # Effacer l'ancien Treeview (en supprimant tous ses éléments)
        self.tree.delete(*self.tree.get_children())
        
        # Récupérer les noms de sommets et préparer les colonnes
        sommets = getattr(algo_instance, "_BellmanFord__lstSommets", None)
        if sommets is None:
            sommets = getattr(algo_instance, "_Dijkstra__lstSommets", None)
            
        if sommets is not None:
            noms = [s.getNom() for s in sommets]
        else:
            noms = [f"S{j}" for j in range(len(algo_instance.tableauD[0]))]

        nb_col = len(noms)
        nb_lignes = len(algo_instance.tableauD)
        
        # Configuration des colonnes du Treeview
        colonnes = ["Etape"] + [f"d({nom})" for nom in noms]
        self.tree["columns"] = colonnes
        self.tree["show"] = "headings" # Masquer la colonne d'icônes par défaut
        
        # Configurer les en-têtes
        self.tree.heading("Etape", text="")
        self.tree.column("Etape", width=120, anchor=tk.W)
        
        for col in colonnes[1:]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=60, anchor=tk.CENTER)
            
        # Insérer les données
        def format_val(val):
            if val == float("inf"):
                return "+∞"
            return str(val)

        # Ligne d'initialisation (index 0)
        valeurs_init = ["Initialisation"] + [format_val(x) for x in algo_instance.tableauD[0]]
        self.tree.insert("", "end", values=valeurs_init)
        
        # Lignes d'itération (index 1 à nb_lignes-1)
        for i in range(1, nb_lignes):
            valeurs_iter = [f"Itération {i}"] + [format_val(x) for x in algo_instance.tableauD[i]]
            self.tree.insert("", "end", values=valeurs_iter)

    def demarrer(self):
        """Lance la boucle principale de Tkinter."""
        self.root.mainloop()

if __name__ == "__main__":
    pass
