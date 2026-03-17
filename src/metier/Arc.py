class Arc:
    def __init__(self, dep, arr, poids):
        self.__dep = dep
        self.__arr = arr
        self.__poids = poids
    def getDep(self):
        return self.__dep
    def getArr(self):
        return self.__arr
    def getPoids(self):
        return self.__poids
    def __str__(self):
        return f"{self.__dep} -> {self.__arr} ({self.__poids})"