
def bin_to_dec():
    binario = "010111"
    decimal = 0
    pos = len(binario)-1
    for i in binario:
        decimal += 2**pos * int(i)
        pos -=1
    return decimal

def bin_to_oct(bina):
    if (len(bina) % 3) != 0:
        r = int(bina) % 3
        bina = r*"0" + bina
    valor = []
    resultado = ""
    l = [bina[i:i+3] for i in range(0, len(bina), 3)]
    print(l)
    for i in l:
        valor.append(4* int(i[0]) + 2* int(i[1]) + 1* int(i[2]))
        
    if valor[0] == 0:
        valor.pop(0)
        
    for j in valor:
        resultado += str(j)
        
    return resultado

def bin_to_hex(bina):
    if (len(bina) % 4) != 0:
        r = len(bina) // 4 + 1
        r = 4 *r - len(bina)
        bina = r*"0" + bina
    valor = []
    resultado = ""
    equivalencia = {"10":"A","11":"B","12":"C","13":"D","14":"E","15":"F"}
    l = [bina[i:i+4] for i in range(0, len(bina), 4)]
    for i in l:
        total = (8* int(i[0]) + 4* int(i[1]) + 2* int(i[2]) + 1* int(i[3]))
        if total >= 10:
            valor.append(equivalencia[str(total)])
        else:
            valor.append(str(total))
    if valor[0] == 0:
        valor.pop(0)
        
    for j in valor:
        resultado += str(j)
        
    return resultado
        
def dec_to_bin(decimal):
    if decimal == 0:
        return 0
    p = []
    binario = ""
    resto = 0
    while decimal > 0:
       resto = decimal % 2
       p.append(str(resto))
       decimal = decimal // 2
    while p:
        binario += p.pop()
    return binario
def dec_to_hex(decimal):
    residuos = []
    pila = []
    valor = ""
    equivalencia = {"10":"A","11":"B","12":"C","13":"D","14":"E","15":"F"}
    if decimal == 0:
        return 0
    while decimal != 0:
        d = decimal % 16
        residuos.append(d)
        decimal = decimal // 16

    for r in residuos:
        if int(r) >= 10:
            pila.append(equivalencia[str(r)])
        elif int(r) <= 9:
            pila.append(str(r))
    for _ in range(len(pila)):
        valor += pila.pop()
    return valor

def dec_to_oct(decimal):
    residuos = []
    pila = []
    valor = ""
    if decimal == 0:
        return 0
    while decimal != 0:
        d = decimal % 8
        residuos.append(d)
        decimal = decimal // 8
    for r in residuos:
        pila.append(str(r))
    for _ in range(len(pila)):
        valor += pila.pop()
    return valor

def hex_to_dec(hexa):
    i = len(hexa) - 1
    valor = 0
    equivalencia = {"A":10,"B":11,"C":12,"D":13,"E":14,"F":15,"a":10,"b":11,"c":12,"d":13,"e":14,"f":15}
    for r in hexa:
        if r in equivalencia:
            r = equivalencia[r]
            
        if int(r) >= 10:
            valor += r*(16**i)
        else:
            valor += int(r)*(16**i)
        i-=1
    return valor

def hex_to_bin(hexa):
    valor = ""
    equivalencia = {"A":10,"B":11,"C":12,"D":13,"E":14,"F":15,"a":10,"b":11,"c":12,"d":13,"e":14,"f":15}
    for r in hexa:
        if r in equivalencia:
            r = equivalencia[r]
        else:
            r = int(r)
        i = 3
        while i >= 0:
            k = r - 2**i
            if k > 0:
                valor += "1"
                r = k
            elif k == 0:
                valor += "1" + i *"0"
                i = -1
            elif k < 0:
                valor += "0"
            i-=1
    return valor

#def hex_to_oct(hexa):
    # PA DESPUES #

def oct_to_dec(octa):
    valor = 0
    i = len(octa) - 1
    for r in octa:
        valor += int(r) *(8**i)
        i-=1 
    return valor

def oct_to_bin(octa):
    valor = ""
    for r in octa:
        i = 2
        r = int(r)
        while i >= 0:
            k = r - 2**i
            if k > 0:
                valor += "1"
                r = k
            elif k == 0:
                valor += "1" + i *"0"
                i = -1
            elif k < 0:
                valor += "0"
            i = i - 1
    return valor 

def oct_to_hex(hexa):
    pass
## == TESTER == ##
import random

def test():
    for i in range(100):
        n = random.randint(0,65535)
        bin_test = bin(n)[2:]
        e_r = hex(n)[2:].upper()
        m_r = bin_to_hex(str(bin_test))
        if e_r == m_r:
            print("gucci")
        else:
            print("joder")
def test_hex():
    for i in range(100):
        n = random.randint(0,65535)
        hex_test = hex(n)[2:]
        e_r = n
        m_r = hex_to_dec(str(hex_test))
        if e_r == m_r:
            print("gucci")
        else:
            print("joder")

