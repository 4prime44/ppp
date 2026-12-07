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
      proba=[tys,setki,dzies,jedno]
      sekret=[kod_tys,kod_setki,kod_dzies,kod_jedno]
      flagi=['-','-','-','-']
      for i in range(0,4):
          if (proba[i] == sekret[i]):
              flagi[i] = '+'
              sekret[i] = 0
      for i in range(0,4):
          if (flagi[i] == '-'):
              for j in range(0,4):
                  if (proba[i] == sekret[j]):
                      flagi[i] = '/'
                      sekret[j] = 0
                      break
      if (flagi == ['+', '+', '+', '+']):
          return "Zgadłeś sekretny kod"
      else:
          for i in range (0,4):
              flagi_str=flagi_str+flagi[i]
      return flagi_str

