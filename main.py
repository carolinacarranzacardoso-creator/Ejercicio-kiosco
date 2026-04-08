precio = 50
cantidad = 4
total = precio + cantidad 
# ERROR: no seria precio + cantidad, sino precio * cantidad
impuesto = total * 10 
# ERROR: no seria total * 10, sino total * 0,10 o total * 10 / 100
total_final = total + impuesto
print(total_final)
