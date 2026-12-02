def sprawdzenie(wejscie, kod):
    flagi_str=""
    tys=(wejscie//1000)
    setki=(wejscie//100)%10
    dzies=(wejscie%100)//10
    jedno=wejscie%10
    kod_tys=kod//1000
    kod_setki=(kod//100)%10
    kod_dzies=(kod%100)//10
    kod_jedno=kod%10
    flagi=['0','0','0','0']
    if (tys == kod_tys):
        flagi[0] = '+'
        kod_tys = 0
    else:
        if (tys == kod_setki):
            flagi[1]='/'
            kod_setki=0
        elif (tys == kod_dzies):
            flagi[2]='/'
            kod_dzies=0
        elif (tys == kod_jedno):
            flagi[3]='/'
            kod_jedno=0
        flagi[0]='-'
    if (setki == kod_setki):
        flagi[1] = '+'
        kod_setki = 0
    else:
        if (setki == kod_tys):
            flagi[0] = '/'
            kod_tys = 0
        elif (setki == kod_dzies):
            flagi[2] = '/'
            kod_dzies = 0
        elif (setki == kod_jedno):
            flagi[3] = '/'
            kod_jedno = 0
        if (flagi[1]=='0'): flagi[1] = '-'
    if (dzies == kod_dzies):
        flagi[2] = '+'
        kod_dzies = 0
    else:
        if (dzies == kod_setki):
            flagi[1] = '/'
            kod_setki = 0
        elif (dzies == kod_tys):
            flagi[0] = '/'
            kod_tys = 0
        elif (dzies == kod_jedno):
            flagi[3] = '/'
            kod_jedno = 0
        if (flagi[2]=='0'): flagi[2]='-'
    if (jedno == kod_jedno):
        flagi[3] = '+'
        kod_jedno = 0
    else:
        if (jedno == kod_tys):
            flagi[0]='/'
            kod_tys=0
        elif (jedno == kod_setki):
            flagi[1]='/'
            kod_setki=0
        elif (jedno == kod_dzies):
            flagi[2]='/'
            kod_dzies=0
        if (flagi[3]=='0'): flagi[3]='-'
    if (flagi == ['+', '+', '+', '+']):
        return "Zgadłeś sekretny kod"
    else:
        for i in range (0,4):
            flagi_str=flagi_str+flagi[i]
    return flagi_str