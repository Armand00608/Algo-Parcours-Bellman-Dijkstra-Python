import os
import metier.Sommet as Sommet
import metier.AnalyseFichier as AnalyseFichier
import metier.BellmanFord as BellmanFord
import metier.Dijkstra as Dijkstra

from metier.Sommet import Sommet
from metier.AnalyseFichier import AnalyseFichier
from metier.BellmanFord import BellmanFord
from metier.Dijkstra import Dijkstra

class Controleur:
	def __init__(self):
		nomFichier = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "Exo1.txt")
		analyseFichier = AnalyseFichier(nomFichier)
		self.__sommets = analyseFichier.getSommets()
		self.__arcs = analyseFichier.getArcs()

	def getSommets(self):
		return self.__sommets

	def getArcs(self):
		return self.__arcs

	def run_bellman_ford(self, depart):
		"""Crée et retourne une instance BellmanFord pour le sommet de départ donné."""
		noms = [s.getNom() for s in self.__sommets]
		if depart not in noms:
			return None
		return BellmanFord(self.__sommets, self.__arcs, depart)

	def run_dijkstra(self, depart):
		"""Crée et retourne une instance Dijkstra pour le sommet de départ donné."""
		noms = [s.getNom() for s in self.__sommets]
		if depart not in noms:
			return None
		return Dijkstra(self.__sommets, self.__arcs, depart)
	