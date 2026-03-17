class Dijkstra:
	def __init__(self, sommets, arcs, depart):
		self.__lstSommets = sommets
		self.__lstArcs = arcs
		self.__depart = depart
		self.__nbIterations = 0
		n = len(sommets)
		self.tableauD = [[0] * n for _ in range(n + 1)]
		self.initialiserTableauD()
		self.executerDijkstra()

	def initialiserTableauD(self):

		for i in range(len(self.__lstSommets)):
			if self.__lstSommets[i].getNom() == self.__depart:
				self.tableauD[0][i] = 0
			else:
				self.tableauD[0][i] = float('inf')

	def _get_adjacents(self):
		"""Retourne la liste d'adjacence : adj[idx_u] = [(idx_v, poids), ...]"""
		adj = {i: [] for i in range(len(self.__lstSommets))}
		for arc in self.__lstArcs:
			idx_u = self.getIndexByName(arc.getDep())
			idx_v = self.getIndexByName(arc.getArr())
			if idx_u is not None and idx_v is not None:
				poids = int(arc.getPoids()) if isinstance(arc.getPoids(), str) else arc.getPoids()
				adj[idx_u].append((idx_v, poids))
		return adj

	def executerDijkstra(self):
		for arc in self.__lstArcs:
			poids = int(arc.getPoids()) if isinstance(arc.getPoids(), str) else arc.getPoids()
			if poids < 0:
				raise ValueError("Erreur : L'algorithme de Dijkstra ne supporte pas les arcs de poids négatif.")

		n = len(self.__lstSommets)
		adj = self._get_adjacents()

		F = set(range(n))

		for i in range(1, n + 1):

			u = min(F, key=lambda x: self.tableauD[i - 1][x])

			F.discard(u)

			self.tableauD[i] = list(self.tableauD[i - 1])

			for idx_v, poids in adj[u]:
				d_u = self.tableauD[i][u]
				d_v = self.tableauD[i][idx_v]
				if d_u != float('inf') and d_v > d_u + poids:
					self.tableauD[i][idx_v] = d_u + poids
		self.__nbIterations = n

	def getSommetByName(self, nom):
		for sommet in self.__lstSommets:
			if sommet.getNom() == nom:
				return sommet
		return None

	def getIndexByName(self, nom):
		for i in range(len(self.__lstSommets)):
			if self.__lstSommets[i].getNom() == nom:
				return i
		return None

	def __str__(self):
		sRet = "Tableau D (Dijkstra) :\n"
		sRet += "-----------------------------------\n"
		return sRet
