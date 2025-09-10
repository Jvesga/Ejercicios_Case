
dia=int(input("Digite un numero: "))
match dia:
    case 1:
        print("El numero digitado corresponde al dia Lunes")
    case 2:
        print("El numero digitado corresponde al dia Martes") 
    case 3:
        print("El numero digitado corresponde al dia Miercoles") 
    case 4:
        print("El numero digitado corresponde al dia Jueves") 
    case 5:
        print("El numero digitado corresponde al dia Viernes")  
    case 6:
        print("El numero digitado corresponde al dia Sabado") 
    case 7:
        print("El numero digitado corresponde al dia Domingo")        
    case _:
        print("El numero digitado es mayor al numero de dias en la semana")