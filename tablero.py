# tablero.py
class Tablero:    
    def __init__(self, archivo):
        self.tam = 9
        self.tablero = leer(archivo)
        self.variables = None 
      
         
    def __str__(self):
        salida=""
        for f in range(self.tam):            
            for c in range(self.tam):
                salida += self.tablero[f][c]                
            salida += "\n"
        return salida
       
    def reset(self):
        for f in range(self.tam):
            for c in range(self.tam):
                self.tablero[f][c]='0'      
   
    def getCelda(self, fila, col):
        return self.tablero[fila][col]
    
    def setCelda(self, fila, col, val):
        self.tablero[fila][col]=val
        
    def getTablero(self):
        return self.tablero
    
def leer(archivo):
    tablero=[]
    try:  
        fich=open(archivo, "r")
        fila=-1
        for cadena in fich:            
            fila=fila+1            
            tablero.append([])            
            valores=cadena.split() 
            for i in range(9):                
                if valores[i] == '0':                    
                    tablero[fila].append('0')
                else:
                    tablero[fila].append(valores[i])
    except:
        print ("Error de fichero")
        fich.close()
    fich.close()
    return (tablero)

class Variable:
    def __init__(self, fila, col, valor):
        self.fila=fila
        self.col=col
        self.id=(fila,col)
        if valor!='0':
            self.domain={valor}
            self.fixed=True
            self.assigned=valor
        else:
            self.domain=set(str(i) for i in range(1,10))
            self.fixed=False
            self.assigned=None
        self.pruned=[]
    def is_assigned(self):
        return self.assigned is not None
    def assign(self, val):
        if self.fixed:
            return False
        if val in self.domain:
            self.assigned=val
            self.domain={val}
            return True
        return False
    def unassign(self, original_domain):
        if not self.fixed:
            self.assigned=None
            self.domain=set(original_domain)
    def remove_from_domain(self, val, cause):
        if val in self.domain:
            self.domain.remove(val)
            self.pruned.append((val,cause))
            return True
        return False
    def restore_prunings(self, cause):
        to_restore=[v for (v,c) in self.pruned if c==cause]
        for v in to_restore:
            self.domain.add(v)
        self.pruned=[p for p in self.pruned if p[1]!=cause]
