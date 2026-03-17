
"""Point d'entrée : lance l'IHM CUI (menu Bellman-Ford / Dijkstra)."""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from Controleur import Controleur
from vue.IhmGui import IhmGui

if __name__ == "__main__":
	controleur = Controleur()
	ihm = IhmGui(controleur)
	ihm.demarrer()
