from tkinter import *
import time

window = Tk()
window.title("4-Gewinnt")
platzierung = ['white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white','white',]
Farbe = ['red','blue']
Farbwahl = 0
win = 0


def senkcheck():
    global platzierung
    global Farbe
    for i in range(2):
        scheck = 41
        for u in range(21):
            if platzierung[scheck] == Farbe[i]:
                scheckcheck = scheck
                zaehler = 0
                Farbcheck = Farbe[i]
                scheck -= 1
                while Farbcheck == Farbe[i]:
                    scheckcheck -= 7
                    Farbcheck = platzierung[scheckcheck]
                    zaehler += 1
                    if zaehler == 4:
                        return(Farbe[i])
            else:
                scheck -= 1

def waagecheck():
    global platzierung
    global Farbe
    wlist = [48,47,46,45,44,43,42]
    for i in range(2):
        wcheck = 0
        for u in range(24):
            if wcheck in wlist:
                wcheck -= 34
            if platzierung[wcheck] == Farbe[i]:
                wcheckcheck = wcheck
                zaehler = 0
                Farbcheck = Farbe[i]
                wcheck += 7
                while Farbcheck == Farbe[i]:
                    wcheckcheck += 1
                    if wcheckcheck in wlist:
                        wcheckcheck -= 1
                    Farbcheck = platzierung[wcheckcheck]
                    zaehler += 1
                    if zaehler == 4:
                        return (Farbe[i])
            else:
                wcheck += 7

def diagonallucheck():
    global platzierung
    global Farbe
    dialiste1 = [21,22,23,24,28,29,30,31,35,36,37,38]
    for i in range(2):
        diacheck = 0
        for u in range(12):
            diacheck = dialiste1[u]
            if platzierung[diacheck] == Farbe[i]:
                diacheckcheck = diacheck
                zaehler = 0
                Farbcheck = Farbe[i]
                while Farbcheck == Farbe[i]:
                    diacheckcheck -= 6
                    Farbcheck = platzierung[diacheckcheck]
                    zaehler += 1
                    if zaehler == 4:
                        return(Farbe[i])

def diagonallocheck():
    global platzierung
    global Farbe
    dialiste2 = [24,25,26,27,31,32,33,34,38,39,40,41]
    for i in range(2):
        diacheck = 0
        for u in range(12):
            diacheck = dialiste2[u]
            if platzierung[diacheck] == Farbe[i]:
                diacheckcheck = diacheck
                zaehler = 0
                Farbcheck = Farbe[i]
                while Farbcheck == Farbe[i]:
                    diacheckcheck -= 8
                    Farbcheck = platzierung[diacheckcheck]
                    zaehler += 1
                    if zaehler == 4:
                        return(Farbe[i])


def pruefen():
    checkliste = []
    checkliste.append(senkcheck())
    checkliste.append(waagecheck())
    checkliste.append(diagonallucheck())
    checkliste.append(diagonallocheck())
    if 'red' in checkliste:
        return('red')
    elif 'blue' in checkliste:
        return('blue')

def sieg():
    global win
    win = 1
    knopf()

def platzieren(i):
    global platzierung
    global Farbwahl
    global Farbe
    platz = i + 35
    jojojo = 6
    obenfarbe = Farbe[Farbwahl]
    while jojojo != 0:
        try:
            if platzierung[platz] in Farbe:
                platz = platz - 7
            else:
                platzierung.pop(platz)
                platzierung.insert(platz, obenfarbe)
                jojojo = 0
                if Farbwahl == 1:
                    Farbwahl -= 1
                else:
                    Farbwahl += 1
        except:
            jojojo = 0
            print('no')

    knopf()
    feld()

def knopf():
    global win
    global Farbwahl
    global btn
    global winner
    if win == 1:
        for i in range(7):
            spalte = i
            btn = Button(
                text='Sieger',
                relief="solid",
                width=8,
                height=4,
                borderwidth=1,
                bg=winner,
                fg="white",
                font=('arial', 10),
            )
            btn.grid(row=1, column=spalte, padx="0.1", pady="0.1")
    else:
        for i in range(7):
            spalte = i
            btn = Button(
                relief="solid",
                width=8,
                height=4,
                borderwidth=1,
                bg=Farbe[Farbwahl],
                fg="white",
                font=('arial', 10),
                command=lambda i= spalte: platzieren(i)
            )
            btn.grid(row=1, column=spalte, padx="0.1", pady="0.1")

def feld():
    global platzierung
    global winner
    zeile = 3
    spalte = 0
    for i in range(7):
        zahl = i
        oben = Label(
            relief="solid",
            width=8,
            height=4,
            borderwidth=3,
            bg='black',
            fg="white",
            font=('arial', 10),
        )
        oben.grid(row=2, column=zahl, padx="0.1", pady="0.1")
    for i in range(42):
        feld = Label(
            relief="solid",
            width=8,
            height=4,
            borderwidth=3,
            bg=platzierung[i],
            fg="white",
            font=('arial', 10),
        )
        feld.grid(row=zeile, column=spalte, padx="0.1", pady="0.1")
        spalte += 1
        if spalte == 7:
            spalte = 0
            zeile += 1
        if pruefen() == 'red':
            winner = 'red'
            sieg()
        if pruefen() == 'blue':
            winner = 'blue'
            sieg()
knopf()
feld()

window.mainloop()