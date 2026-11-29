def najtezija_dva(t1, t2, t3):
    print(f"prvi kamen {t1}, drugi kamen {t2}, treći kamen {t3}")
    if t1 == t2 or t1 == t3 or t2 == t3:
        print("imamo bar dva ista kamena")
        if t1 == t2 and t3 < t1:
            print("Izaberi prvi in drugi kamen")
        elif t1 == t3 and t2 < t1:
            print("Izaberi prvi in tretiji kamen")
        elif t2 == t3 and t1 < t2:
            print("Izaberi drugi in tretiji kamen")
        else:
            print("nemogu odredit dva najteža kamna")
    else:
        if t1 < t2 and t1 < t3:
            print("Izaberi drugi in tretiji kamen")
        elif t2 < t1 and t2 < t3:
            print("Izaberi prvi in tretiji kamen")
        else:
            print("Izaberi prvi in drugi kamen")
        
def krompir(stevilo_krompirjev):
    while stevilo_krompirjev >= 4:
        stevilo_krompirjev = stevilo_krompirjev - 4
        print(stevilo_krompirjev)
    return stevilo_krompirjev
 
 
def main():
    #najtezija_dva(3,5,3)
    stevilo_krompirov = krompir(76)
    if stevilo_krompirov >= 4:
        print(f"ostalo je {stevilo_krompirov} krompirjev v zaboju")
    elif stevilo_krompirov == 0:
        print("krompirjev ni več v zaboju")


if __name__=="__main__":
    main()