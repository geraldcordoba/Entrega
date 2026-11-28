print("Operaciones geométricas")
PI=3.1416
def area_círculo(Radio):
    Area=PI * (Radio**2)
    return Area
area=area_círculo(6)
print(f"El área del circulo con radio 6 es de {area}")
def perímetro_circulo(Radio):
    perímetro=2*PI*Radio
    return perímetro
perímetro=perímetro_circulo(6)
print(f"El perímetro del circulo de radio 6 es {perímetro}")



def area_rectángulo(Base, altura):
    Area=(Base*altura)
    return Area
print(f"El area del rectángulo es de: {area}")
area_rectángulo(10,5)

def perímetro_rectángulo(Base, altura):
    perímetro=((Base*2) + (altura*2))
    return perímetro
perímetro=perímetro_rectángulo(10,5)
print(f"El area del rectángulo es de: {perímetro}")



