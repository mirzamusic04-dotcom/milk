def najtezija_dva(t1, t2, t3):      
    if t1 < t2 and t1 < t3:
        print("Izberi drugi in tretiji kamen")
    elif t2 < t1 and t2 < t3:
        print("Izberi prvi in tretiji kamen")
    else:
        print("Izberi prvi in drugi kamen") 
        
def krompir(stevilo_krompirjev):
    while stevilo_krompirjev >= 4:
        stevilo_krompirjev = stevilo_krompirjev - 4
        print(stevilo_krompirjev)
    return stevilo_krompirjev
 
 
def main():
    #najtezija_dva(4,2,5)
    stevilo_krompirov = krompir(20)
    if stevilo_krompirov >= 4:
        print(f"ostalo je {stevilo_krompirov} krompirjev v zaboju")
    elif stevilo_krompirov == 0:
        print("krompirjev ni več v zaboju")

if __name__=="__main__":
    main()