class LireFichier:
	def __init__(self, nomFichier):
		erreur = self.verifierFichier(nomFichier)
		if not erreur:
			self.Lire(nomFichier)
		else:
			print(erreur)
			
	
	def verifierFichier(self, nomFichier):
		try:
			with open(nomFichier, 'r') as f:
				lignes = f.readlines()
				if not lignes:
					return "Le fichier est vide."
				if not all(ligne.strip() for ligne in lignes):
					return "Le fichier contient des lignes vides."
				if 
		not lignes[0].strip().isdigit():
			return "La première ligne doit être un chiffre."
		except FileNotFoundError:
			return "Le fichier n'existe pas."
		except IOError:
			return "Une erreur s'est produite lors de la lecture du fichier."
		