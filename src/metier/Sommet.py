class Sommet:
	def __init__(self, id, nom):
		self.__id = id
		self.__nom = nom
	def getId(self):
		return self.__id
	def getNom(self):
		return self.__nom
	def __str__(self):
		return self.__nom