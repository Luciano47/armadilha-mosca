class Ovo:
    def tocar(self,ip): return {"preso":True,"ip":ip,"alerta":"invasor no ovo"}
class Mosca:
    def __init__(self): self.ovos=[Ovo() for _ in range(100)]
    def vigiar(self,ip): return self.ovos[0].tocar(ip)
