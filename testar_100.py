from armadilha_mosca import Mosca
print(f"{sum(Mosca().vigiar('1.2.3.4')['preso'] for _ in range(100))}/100")
