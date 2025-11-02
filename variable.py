class Variable:
    def __init__(self, fila, columna, valor_inicial):
        self.fila = fila
        self.columna = columna
        if valor_inicial != '0' and valor_inicial is not None:
            self.fixed = True
            self.domain = {valor_inicial}
            self.dominioInicial = {valor_inicial}
            self.assigned = valor_inicial
        else:
            self.fixed = False
            self.domain = set(str(i) for i in range(1, 10))
            self.dominioInicial = set(self.domain)
            self.assigned = None
        self.traza = False

    def is_assigned(self):
        return self.assigned is not None

    def assign(self, valor):
        if self.fixed:
            return False
        if valor not in self.domain:
            return False
        self.assigned = valor
        self.domain = {valor}
        return True

    def unassign(self):
        if self.fixed:
            return False
        self.assigned = None
        self.domain = set(self.dominioInicial)
        return True

    def quitarValorDominio(self, valor):
        if valor in self.domain:
            if len(self.domain) == 1:
                self.domain = set()
            else:
                self.domain.discard(valor)
            if self.assigned == valor and not self.fixed:
                self.assigned = None
            return True
        return False

    def anadirValorDominio(self, valor):
        if valor not in self.domain:
            self.domain.add(valor)
            return True
        return False

    def fijar(self, valor):
        self.fixed = True
        self.assigned = valor
        self.domain = {valor}
        self.dominioInicial = {valor}
        return True

    def resetearDominioInicial(self):
        self.dominioInicial = set(self.domain)


    def __repr__(self):
        return f"Variable(fila={self.fila}, columna={self.columna}, asignada={self.asignada}, dominio={sorted(self.dominio)})"
