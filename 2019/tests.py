def fuel_value(weight:int,recursive:bool=False)->int:
    if weight<=0:
        return
    fuel=(weight//3)-2
    if fuel<0: fuel=0
    if recursive and fuel>0:
        fuel+=fuel_value(fuel,True)
    return fuel

print(fuel_value(1969,True))
