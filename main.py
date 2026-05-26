print("Calcul d’un prêt immobilier ou d’un crédit à la consommation")
s=float(input("Entrer le montant du prêt ou crédit: "))
t=float(input("Entrer le taux annuel en %: "))
n=int(input("Entrer le nombre d'années: "))

tm=t/12/100
a=(1+tm)**(12*n)
m=s*tm*a/(a-1)

print("La mensualité avec intérêts est de",round(m,2),"euros")
print("le montant des intérêts remboursés sont de",round(m*12*n-s,2),"euros.")
print("\nTableau d'amortissement:")
print("Mois - Mensualité - Intérêts - Capital remboursé - Capital restant du - Intérêts remboursés")
ir=0.0
for j in range(n*12):
    i=tm*s
    cr=m-i
    crd=s-cr
    ir=i+ir
    print("",j+1," -  ",round(m,1)," - ",round(i,1)," -   ",round(cr,1),"   -   ",round(crd,1),"  -  ",round(ir,2))
    s=crd