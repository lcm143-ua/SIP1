import time
from tablero import Variable

class Backtracking:
    def __init__(self):
        self.ContadorRecursiones = 0
        self.ContadorAsignaciones = 0
        self.TiempoInicio = None
        self.TiempoFin = None
        self.SolucionEncontrada = False
        self.Tablero = None
        self.Variables = None

    def ejecutar(self, tablero):
        self.Tablero = tablero
        self.Variables = self._crearVariablesDesdeTablero()
        self.ContadorRecursiones = 0
        self.ContadorAsignaciones = 0
        self.SolucionEncontrada = False
        self.TiempoInicio = time.time()
        resultado = self._backtrackingRecursivo(0)
        self.TiempoFin = time.time()
        if resultado:
            self._actualizarTableroConSolucion()
        return resultado

    def _crearVariablesDesdeTablero(self):
        lista = []
        for fila in range(9):
            for columna in range(9):
                valor = self.Tablero.getCelda(fila, columna)
                lista.append(Variable(fila, columna, valor))
        return lista

    def _backtrackingRecursivo(self, k):
        self.ContadorRecursiones += 1
        if k >= len(self.Variables):
            self.SolucionEncontrada = True
            return True
        variableActual = self.Variables[k]
        if variableActual.fixed:
            return self._backtrackingRecursivo(k + 1)
        for valor in sorted(list(variableActual.domain)):
            if self._esValidaAsignacion(variableActual, valor):
                dominio_original = set(variableActual.domain)
                if variableActual.assign(valor):
                    self.ContadorAsignaciones += 1
                    if self._backtrackingRecursivo(k + 1):
                        return True
                    variableActual.unassign(dominio_original)
        return False

    def _esValidaAsignacion(self, variable, valor):
        return self._filaValida(variable, valor) and self._columnaValida(variable, valor) and self._subcuadroValido(variable, valor)

    def _filaValida(self, variable, valor):
        fila = variable.fila
        for v in self.Variables:
            if v.fila == fila and v is not variable and v.assigned == valor:
                return False
        return True

    def _columnaValida(self, variable, valor):
        columna = variable.col
        for v in self.Variables:
            if v.col == columna and v is not variable and v.assigned == valor:
                return False
        return True

    def _subcuadroValido(self, variable, valor):
        filaInicio = (variable.fila // 3) * 3
        columnaInicio = (variable.col // 3) * 3
        for v in self.Variables:
            if v is variable:
                continue
            if filaInicio <= v.fila < filaInicio + 3 and columnaInicio <= v.col < columnaInicio + 3:
                if v.assigned == valor:
                    return False
        return True

    def _actualizarTableroConSolucion(self):
        for v in self.Variables:
            if v.assigned is not None:
                self.Tablero.setCelda(v.fila, v.col, v.assigned)

    def resumen(self):
        tiempo = None
        if self.TiempoInicio is not None and self.TiempoFin is not None:
            tiempo = self.TiempoFin - self.TiempoInicio
        return {
            "SolucionEncontrada": self.SolucionEncontrada,
            "ContadorRecursiones": self.ContadorRecursiones,
            "ContadorAsignaciones": self.ContadorAsignaciones,
            "TiempoSegundos": tiempo
        }
