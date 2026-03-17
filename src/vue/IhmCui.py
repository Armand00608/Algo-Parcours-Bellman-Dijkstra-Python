# -*- coding: utf-8 -*-
"""
IHM CUI (Interface Homme-Machine en ligne de commande).
Affiche les résultats des algorithmes Bellman-Ford et Dijkstra.
Suit le modèle MVC : la vue ne fait qu'afficher et lire les entrées utilisateur.
"""


class IhmCui:
	"""Interface en mode console pour Bellman-Ford et Dijkstra."""

	def __init__(self, controleur):
		self.__controleur = controleur

	# --- Méthodes principales (exposées à l'extérieur) ---

	def lancer_bellman_ford(self):
		"""Demande le sommet de départ, lance Bellman-Ford et affiche le tableau des distances."""
		self._afficher_titre("Algorithme de Bellman-Ford")
		depart = self._lire_sommet_depart()
		if depart is None:
			return
		bf = self.__controleur.run_bellman_ford(depart)
		if bf is None:
			self._afficher_erreur("Impossible de lancer Bellman-Ford (sommet inconnu ou erreur).")
			return
		print(self._formater_tableau_bellman(bf))
		self._attendre_entree()

	def lancer_dijkstra(self):
		"""Demande le sommet de départ, lance Dijkstra et affiche le résultat."""
		self._afficher_titre("Algorithme de Dijkstra")
		depart = self._lire_sommet_depart()
		if depart is None:
			return
		dij = self.__controleur.run_dijkstra(depart)
		if dij is None:
			self._afficher_erreur("Impossible de lancer Dijkstra (sommet inconnu ou erreur).")
			return
		print(self._formater_resultat_dijkstra(dij))
		self._attendre_entree()

	# --- Méthodes utilitaires (internes) ---

	def _afficher_menu(self):
		"""Affiche le menu principal et retourne le choix sous forme de chaîne."""
		print("\n" + "=" * 50)
		print("  Parcours de graphes : Bellman-Ford / Dijkstra")
		print("=" * 50)
		print("  1. Lancer Bellman-Ford")
		print("  2. Lancer Dijkstra")
		print("  3. Afficher le graphe")
		print("  0. Quitter")
		print("=" * 50)
		return self._lire_entree("Votre choix : ").strip()

	def _afficher_graphe(self):
		"""Affiche la liste des sommets et des arcs du graphe."""
		self._afficher_titre("Graphe chargé")
		sommets = self.__controleur.getSommets()
		arcs = self.__controleur.getArcs()
		print("Sommets :", ", ".join(s.getNom() for s in sommets))
		print("Arcs :")
		for a in arcs:
			print(f"  {a}")
		self._attendre_entree()

	def _formater_tableau_bellman(self, bf):
		"""Construit la chaîne du tableau des distances (style tableau)."""
		sommets = getattr(bf, "_BellmanFord__lstSommets", None)
		if sommets is not None:
			noms = [s.getNom() for s in sommets]
		else:
			noms = [f"S{j}" for j in range(len(bf.tableauD[0]))]
		nb_col = len(noms)
		nb_lignes = len(bf.tableauD)
		w_label = 14
		w_cell = 5
		sep = "|"

		def ligne_sep():
			return "+" + "-" * w_label + "+" + ("-" * w_cell + "+") * nb_col + "\n"

		def format_val(val):
			if val == float("inf"):
				return "+∞"
			return str(val)

		s = ligne_sep()
		s += sep + "".ljust(w_label) + sep
		for nom in noms:
			s += f"d({nom})".center(w_cell) + sep
		s += "\n"
		s += ligne_sep()
		s += sep + "Initialisation".ljust(w_label) + sep
		for j in range(nb_col):
			s += format_val(bf.tableauD[0][j]).center(w_cell) + sep
		s += "\n"
		s += ligne_sep()
		for i in range(1, nb_lignes):
			s += sep + f"Itération {i}".ljust(w_label) + sep
			for j in range(nb_col):
				s += format_val(bf.tableauD[i][j]).center(w_cell) + sep
			s += "\n"
			s += ligne_sep()
		return s

	def _formater_resultat_dijkstra(self, dij):
		"""Construit la chaîne du tableau des distances Dijkstra (même format que Bellman-Ford)."""
		sommets = getattr(dij, "_Dijkstra__lstSommets", None)
		if sommets is not None:
			noms = [s.getNom() for s in sommets]
		else:
			noms = [f"S{j}" for j in range(len(dij.tableauD[0]))]
		nb_col = len(noms)
		nb_lignes = len(dij.tableauD)
		w_label = 14
		w_cell = 5
		sep = "|"

		def ligne_sep():
			return "+" + "-" * w_label + "+" + ("-" * w_cell + "+") * nb_col + "\n"

		def format_val(val):
			if val == float("inf"):
				return "+∞"
			return str(val)

		s = ligne_sep()
		s += sep + "".ljust(w_label) + sep
		for nom in noms:
			s += f"d({nom})".center(w_cell) + sep
		s += "\n"
		s += ligne_sep()
		s += sep + "Initialisation".ljust(w_label) + sep
		for j in range(nb_col):
			s += format_val(dij.tableauD[0][j]).center(w_cell) + sep
		s += "\n"
		s += ligne_sep()
		for i in range(1, nb_lignes):
			s += sep + f"Itération {i}".ljust(w_label) + sep
			for j in range(nb_col):
				s += format_val(dij.tableauD[i][j]).center(w_cell) + sep
			s += "\n"
			s += ligne_sep()
		return s

	def _afficher_titre(self, titre):
		"""Affiche un titre encadré."""
		print("\n" + "-" * len(titre))
		print(titre)
		print("-" * len(titre))

	def _afficher_erreur(self, message):
		"""Affiche un message d'erreur."""
		print(f"Erreur : {message}")

	def _lire_entree(self, prompt=""):
		"""Lit une ligne saisie par l'utilisateur."""
		try:
			return input(prompt)
		except EOFError:
			return ""

	def _lire_sommet_depart(self):
		"""Demande le nom du sommet de départ et le retourne, ou None pour annuler."""
		sommets = self.__controleur.getSommets()
		noms = [s.getNom() for s in sommets]
		print("Sommets disponibles :", ", ".join(noms))
		depart = self._lire_entree("Sommet de départ (vide pour annuler) : ").strip()
		if not depart:
			return None
		if depart not in noms:
			self._afficher_erreur(f"Sommet '{depart}' inconnu.")
			return None
		return depart

	def _attendre_entree(self):
		"""Demande à l'utilisateur d'appuyer sur Entrée pour continuer."""
		self._lire_entree("\nAppuyez sur Entrée pour continuer...")

	def demarrer(self):
		"""Boucle principale du menu."""
		while True:
			choix = self._afficher_menu()
			if choix == "0":
				print("Au revoir.")
				break
			if choix == "1":
				self.lancer_bellman_ford()
			elif choix == "2":
				self.lancer_dijkstra()
			elif choix == "3":
				self._afficher_graphe()
			else:
				self._afficher_erreur("Choix invalide.")
