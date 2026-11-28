nombre= "Emir"
ApellidoPaterno="Fernandez"
ApellidoMaterno="Rebolledo"
fechadenacimiento="2008-08-04"
sexo="H"
entidadFederativa="VZ"
final="RBMA0"
Curp=ApellidoPaterno[0:2]+ApellidoMaterno[0:1]+nombre[0:1]
Curp=Curp+fechadenacimiento[2:4]+fechadenacimiento[5:7]+fechadenacimiento[8:10]
Curp=Curp+sexo+entidadFederativa+final

print(Curp.replace("DZ", "DZ"))
print(Curp)