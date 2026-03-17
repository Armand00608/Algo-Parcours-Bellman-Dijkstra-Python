class BellmanFord:
	def __init__(self, sommets, arcs, depart):
		self.__lstSommets = sommets
		self.__lstArcs = arcs
		self.__depart = depart
		self.__nbIterations = 0
		self.tableauD = [[0] * len(sommets) for _ in range(len(sommets))]
		self.initialiserTableauD()
		self.executerBellmanFord()

	def executerBellmanFord(self):
		n = len(self.__lstSommets)
		
		for i in range(1, n):

			self.tableauD[i] = list(self.tableauD[i - 1])
			
			for arc in self.__lstArcs:
				u = arc.getDep()
				v = arc.getArr()
				poids = int(arc.getPoids()) if isinstance(arc.getPoids(), str) else arc.getPoids()
				idx_u = self.getIndexByName(u)
				idx_v = self.getIndexByName(v)
				if idx_u is None or idx_v is None:
					continue
				d_u = self.tableauD[i][idx_u]
				d_v = self.tableauD[i][idx_v]
				
				if d_u != float('inf') and d_v > d_u + poids:
					self.tableauD[i][idx_v] = d_u + poids
			if self.tableauD[i] == self.tableauD[i - 1]:
				
				self.tableauD = self.tableauD[:i+1]
				break
			
		self.__nbIterations = len(self.tableauD) - 1

	def initialiserTableauD(self):
		for i in range(len(self.__lstSommets)):
			if self.__lstSommets[i].getNom() == self.__depart:
				self.tableauD[0][i] = 0
			else:
				self.tableauD[0][i] = float('inf')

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
		sRet = "Tableau D :\n"
		sRet += "-----------------------------------\n"