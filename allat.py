class Allat:
    def __init__(self, nev_, faj_, eletkor_, elohely_, meret_):
        self.nev = nev_
        self.faj = faj_
        self.eletkor = eletkor_
        self.elohely = elohely_
        self.meret = meret_

    def __str__(self):
        return f"{self.nev} {(self.faj).upper()} {self.eletkor} éves, élőhelye {self.elohely}, mérete {self.meret}"
    
class Madar(Allat):
    def __init__(self, nev_, eletkor_):
        super().__init__(nev_, "kétéltű", eletkor_, "levegő", "kicsi")


class Keteltu(Allat):
    def __init__(self, nev_, eletkor_):
        super().__init__(nev_, "kétéltű", eletkor_, "tó", "apró")


class Hullo(Allat):
    def __init__(self, nev_, eletkor_):
        super().__init__(nev_, "hüllő", eletkor_, "szikla", "kicsi")