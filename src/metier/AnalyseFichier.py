import metier.Sommet as Sommet
import metier.Arc as Arc
from metier.Sommet import Sommet
from metier.Arc import Arc
class AnalyseFichier:
	def __init__(self, nomFichier):
		statut = self.verifierFichier(nomFichier)
		if statut != "OK":
			print(statut)
			return None
		self.__lstSommets = []
		self.__lstArcs = []
		self.traiterFichier(nomFichier)		
		
	
	def verifierFichier(self, nomFichier):
		try:
			with open(nomFichier, 'r', encoding='utf-8') as f:
				# On lit et on ignore d'emblée les lignes vides pour éviter les faux positifs (ex: saut de ligne à la fin du fichier)
				lignes = [ligne.strip() for ligne in f.readlines() if ligne.strip()]

				if not lignes:
					return "Erreur : Le fichier est vide."

				# 1. Vérification de la première ligne (ex: "5 7")
				en_tete = lignes[0].split()
				if len(en_tete) != 2 or not en_tete[0].isdigit() or not en_tete[1].isdigit():
					return "Erreur : La première ligne doit contenir exactement deux entiers (sommets et arcs séparés par un espace)."

				nb_sommets = int(en_tete[0])
				nb_arcs = int(en_tete[1])

				# 2. Vérification du nombre total de lignes
				lignes_attendues = 1 + nb_sommets + nb_arcs
				if len(lignes) != lignes_attendues:
					return f"Erreur : Le fichier devrait contenir {lignes_attendues} lignes de données, mais en contient {len(lignes)}."

				# 3. Récupération des noms des sommets autorisés
				noms_sommets = lignes[1:nb_sommets + 1]

				# 4. Vérification du format des arcs
				for i in range(nb_sommets + 1, len(lignes)):
					arc_data = lignes[i].split()
					
					# Vérifier qu'il y a bien 3 éléments (Départ Arrivée Poids)
					if len(arc_data) != 3:
						return f"Erreur à la ligne {i+1} : Un arc doit être défini par 'Départ Arrivée Poids'."
					
					ville_dep, ville_arr, poids = arc_data

					# Vérifier si les villes existent bien dans la liste des sommets
					if ville_dep not in noms_sommets or ville_arr not in noms_sommets:
						return f"Erreur à la ligne {i+1} : La ville '{ville_dep}' ou '{ville_arr}' n'est pas déclarée en haut du fichier."

					# Vérifier si le poids est un nombre entier (le try/except gère les signes négatifs, contrairement à isdigit)
					try:
						int(poids)
						
					except ValueError:
						return f"Erreur à la ligne {i+1} : Le poids '{poids}' n'est pas un nombre entier valide."

				return "OK"

		except FileNotFoundError:
			return "Erreur : Le fichier n'existe pas."
		except IOError:
			return "Erreur : Une erreur s'est produite lors de la lecture du fichier."

	def traiterFichier(self, nomFichier):
		try:
			with open(nomFichier, 'r', encoding='utf-8') as f:
				lignes = [ligne.strip() for ligne in f.readlines() if ligne.strip()]

			nb_sommets = int(lignes[0].split()[0])
			nb_arcs = int(lignes[0].split()[1])

			for i in range(1, len(lignes)):
				if i <= nb_sommets:
					self.__lstSommets.append(Sommet(i, lignes[i]))
				else:
					parties = lignes[i].split()
					self.__lstArcs.append(Arc(parties[0], parties[1], int(parties[2])))

		except FileNotFoundError:
			return "Erreur : Le fichier n'existe pas."
		except IOError:
			return "Erreur : Une erreur s'est produite lors de la lecture du fichier."

	def getSommets(self):
		return self.__lstSommets
	def getArcs(self):
		return self.__lstArcs