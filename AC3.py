import time
from collections import deque
from tablero import Variable

class AC3:
    def __init__(self):
        self.ContadorRevisiones = 0
        self.ContadorEliminaciones = 0
        self.TiempoInicio = None
        self.TiempoFin = None
        self.SolucionPosible = True
        self.Tablero = None
        self.Variables = None
        self.tam = 9

    def ejecutar(self, tablero):
        self.Tablero = tablero
        self.Variables = self._crearVariablesDesdeTablero()
        self._publicarMatrizEnTablero()
        self.ContadorRevisiones = 0
        self.ContadorEliminaciones = 0
        self.SolucionPosible = True
        self.TiempoInicio = time.time()
        print("Dominios antes de aplicar AC3:\n")
        self._imprimirDominios()
        cola = self._inicializarCola()
        visitados = set(cola)
        while cola and self.SolucionPosible:
            (i, j) = cola.popleft()
            self.ContadorRevisiones += 1
            if self._revisarArco(i, j):
                vi = self.Variables[i]
                if len(vi.domain) == 0:
                    f1, c1 = vi.fila, vi.col
                    print(f"\nDominio vacío en Variable ({f1},{c1}) → No hay solución.")
                    self.SolucionPosible = False
                    break
                vecinos = self._vecinosDeIndice(i)
                for n in vecinos:
                    if n != j and (n, i) not in visitados:
                        cola.append((n, i))
                        visitados.add((n, i))
        self.TiempoFin = time.time()
        if self.SolucionPosible:
            print("\nDominios después de aplicar AC3:\n")
            self._imprimirDominios()
            self._actualizarTableroConDominiosUnitarios()
            self._publicarMatrizEnTablero()
        return self.SolucionPosible

    def _crearVariablesDesdeTablero(self):
        lista = []
        for fila in range(self.tam):
            for columna in range(self.tam):
                valor = self.Tablero.getCelda(fila, columna)
                lista.append(Variable(fila, columna, valor))
        return lista

    def _publicarMatrizEnTablero(self):
        matriz = [[None for _ in range(self.tam)] for _ in range(self.tam)]
        idx = 0
        for fila in range(self.tam):
            for columna in range(self.tam):
                matriz[fila][columna] = self.Variables[idx]
                idx += 1
        # Publicar en el objeto tablero para que otros algoritmos (FC) reutilicen las Variables
        setattr(self.Tablero, 'variables', matriz)


    def _inicializarCola(self):
        cola = deque()
        for i in range(len(self.Variables)):
            for j in range(len(self.Variables)):
                if i != j and self._estanRelacionadas(self.Variables[i], self.Variables[j]):
                    cola.append((i, j))
        return cola

    def _estanRelacionadas(self, v1, v2):
        if v1.fila == v2.fila:
            return True
        if v1.col == v2.col:
            return True
        if (v1.fila // 3) == (v2.fila // 3) and (v1.col // 3) == (v2.col // 3):
            return True
        return False

    def _revisarArco(self, i, j):
        modificado = False
        v1 = self.Variables[i]
        v2 = self.Variables[j]
        for valor1 in list(v1.domain):
            tieneSoporte = False
            for valor2 in v2.domain:
                if self._esValido(v1, valor1, v2, valor2):
                    tieneSoporte = True
                    break
            if not tieneSoporte:
                v1.domain.remove(valor1)
                self.ContadorEliminaciones += 1
                modificado = True
        return modificado

    def _esValido(self, v1, valor1, v2, valor2):
        if (v1.fila == v2.fila) or (v1.col == v2.col) or ((v1.fila // 3) == (v2.fila // 3) and (v1.col // 3) == (v2.col // 3)):
            return valor1 != valor2
        return True

    def _vecinosDeIndice(self, indice):
        vecinos = []
        v = self.Variables[indice]
        for i in range(len(self.Variables)):
            if i == indice:
                continue
            u = self.Variables[i]
            if self._estanRelacionadas(v, u):
                vecinos.append(i)
        return vecinos

    def _imprimirDominios(self):
        for v in self.Variables:
            if not v.fixed:
                dominioOrdenado = ",".join(sorted(v.domain))
                print(f"Variable ({v.fila},{v.col}): {{{dominioOrdenado}}}")

    def _actualizarTableroConDominiosUnitarios(self):
        for v in self.Variables:
            if not v.fixed and len(v.domain) == 1:
                valor = next(iter(v.domain))
                v.assigned = valor
                self.Tablero.setCelda(v.fila, v.col, valor)

    def resumen(self):
        tiempo = None
        if self.TiempoInicio is not None and self.TiempoFin is not None:
            tiempo = self.TiempoFin - self.TiempoInicio
        return {
            "SolucionEncontrada": self.SolucionPosible,
            "ContadorRecursiones": self.ContadorRevisiones,
            "ContadorAsignaciones": self.ContadorEliminaciones,
            "TiempoSegundos": tiempo
        }
