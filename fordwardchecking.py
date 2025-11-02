import time
from tablero import Variable

class ForwardChecking:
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
        if hasattr(tablero, "variables") and tablero.variables:
            # ✅ Reutiliza las variables del AC3
            self.Variables = [v for fila in tablero.variables for v in fila if v is not None]
        else:
            # Si no hay variables del AC3, crea nuevas
            self.Variables = self._crearVariablesDesdeTablero()

        self.ContadorRecursiones = 0
        self.ContadorAsignaciones = 0
        self.SolucionEncontrada = False
        self.TiempoInicio = time.time()
        resultado = self._fcRecursivo()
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

    def _fcRecursivo(self):
        self.ContadorRecursiones += 1

        # ✅ Si todas las variables están asignadas → solución encontrada
        if all(v.fixed or getattr(v, "assigned", None) is not None for v in self.Variables):
            self.SolucionEncontrada = True
            return True

        # ✅ Heurística MRV: elige la variable no asignada con el dominio más pequeño
        variable = min(
            (v for v in self.Variables if not v.fixed and getattr(v, "assigned", None) is None),
            key=lambda x: len(x.domain),
            default=None
        )
        if variable is None:
            return True  # No quedan variables por asignar

        # ✅ Heurística LCV: ordena valores por los que menos eliminan
        valores_ordenados = sorted(list(variable.domain), key=lambda val: self._impacto(variable, val))

        for valor in valores_ordenados:
            dominioOriginal = set(variable.domain)
            variable.assign(valor)
            self.ContadorAsignaciones += 1
            causa = f"v{variable.fila}{variable.col}"

            if self._hacerPoda(variable, valor, causa):
                if self._fcRecursivo():
                    return True
                self._restaurarPorCausa(causa)
            else:
                self._restaurarPorCausa(causa)

            try:
                variable.unassign(dominioOriginal)
            except Exception:
                variable.domain = set(dominioOriginal)
                variable.assigned = None

        return False

    def _impacto(self, variable, valor):
        """
        Estima cuántos valores eliminaría 'valor' de los dominios vecinos.
        Cuanto menor sea el impacto, más prometedor es (LCV).
        """
        impacto = 0
        for v in self.Variables:
            if v is variable or v.fixed or getattr(v, "assigned", None) is not None:
                continue
            if (v.fila == variable.fila or v.col == variable.col or
                (v.fila // 3 == variable.fila // 3 and v.col // 3 == variable.col // 3)):
                if valor in v.domain:
                    impacto += 1
        return impacto

    def _hacerPoda(self, variable, valor, causa):
        for v in self.Variables:
            if v is variable or v.fixed or getattr(v, "assigned", None) is not None:
                continue
            mismaFila = (v.fila == variable.fila)
            mismaCol = (v.col == variable.col)
            mismoSubcuadro = ((v.fila // 3) == (variable.fila // 3) and (v.col // 3) == (variable.col // 3))
            if mismaFila or mismaCol or mismoSubcuadro:
                if valor in v.domain:
                    try:
                        v.remove_from_domain(valor, causa)
                    except Exception:
                        v.domain.discard(valor)
                    if len(v.domain) == 0:
                        return False
        return True

    def _restaurarPorCausa(self, causa):
        for v in self.Variables:
            try:
                v.restore_prunings(causa)
            except Exception:
                pass

    def _actualizarTableroConSolucion(self):
        for v in self.Variables:
            if getattr(v, "assigned", None) is not None:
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
