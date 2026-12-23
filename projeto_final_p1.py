def condicao_vitoria (linha1, linha2, linha3):
    if linha1[0]=='X' and linha1[1]=='X' and linha1[2]=='X':
        return 'Vitória do X'
    elif linha1[0]=='O' and linha1[1]=='O' and linha1[2]=='O':
        return 'Vitória do O'
    elif linha2[0]=='X' and linha2[1]=='X' and linha2[2]=='X':
        return 'Vitória do X'
    elif linha2[0]=='O' and linha2[1]=='O' and linha2[2]=='O':
        return 'Vitória do O'
    elif linha3[0]=='X' and linha3[1]=='X' and linha3[2]=='X':
        return 'Vitória do X'
    elif linha3[0]=='O' and linha3[1]=='O' and linha3[2]=='O':
        return 'Vitória do O'# vitorias nas linhas horizontais
    
    elif linha1[0]=='X' and linha2[0]=='X' and linha3[0]=='X':
        return 'Vitória do X'
    elif linha1[0]=='O' and linha2[0]=='O' and linha3[0]=='O':
        return 'Vitória do O'
    elif linha1[1]=='X' and linha2[1]=='X' and linha3[1]=='X':
        return 'Vitória do X'
    elif linha1[1]=='O' and linha2[1]=='O' and linha3[1]=='O':
        return 'Vitória do O'
    elif linha1[2]=='X' and linha2[2]=='X' and linha3[2]=='X':
        return 'Vitória do X'
    elif linha1[2]=='O' and linha2[2]=='O' and linha3[2]=='O':
        return 'Vitória do O' # vitorias nas linhas verticais
    
    elif linha1[0]=='X' and linha2[1]=='X' and linha3[2]=='X':
        return 'Vitória do X'
    elif linha1[0]=='O' and linha2[1]=='O' and linha3[2]=='O':
        return 'Vitória do O'
    elif linha3[0]=='X' and linha2[1]=='X' and linha1[2]=='X':
        return 'Vitória do X'
    elif linha3[0]=='O' and linha2[1]=='O' and linha1[2]=='O':
        return 'Vitória do O' # vitorias nas diagonais
    
    else:
        return '0'

def jogada_valida(x1, y):
    jogadasvalidas = "ABC123"
    if x1 not in jogadasvalidas or y not in jogadasvalidas:
        return 'erro'
    else:
        return 'correto'
    


#esqueleto da tabela inicial


def tabuleiro(numpontosx, numpontosO, linha1, linha2, linha3):
    print('Player X   |   Player O')
    print(f'    {numpontosx}            {numpontosO}')
    print(f'   A  B   C')
    print('1', end=' ')
    for i in range(3):
        if i<2:
            print(linha1[i], end=' | ')
        else:
            print(linha1[i], end='')
            print()
    print(' ---+---+---')
    print('2', end=' ')
    for i in range(3):
        if i<2:
            print(linha2[i], end=' | ')
        else:
            print(linha2[i], end=' ')
            print()
    print(' ---+---+---')
    print('3', end=' ')
    for i in range(3):
        if i<2:
            print(linha3[i], end=' | ')
        else:
            print(linha3[i], end='  ')
            print()       

linha1=[' ',' ',' ']
linha2=[' ',' ',' ']
linha3=[' ',' ',' ']

numpontosx=0
numpontosO=0

 

valido = False
tabuleiro(numpontosx, numpontosO, linha1, linha2, linha3)

while True:
    P1 = input("P1: ").upper()
    if P1 == "X" or P1 == "O":
        while True:
            P2 = input("P2: ").upper()
            if P1 == "X" and P2 == "X":
                print("Caractere já escolhido, use outro.")
                continue
            elif P1 == "O" and P2 == "O":
                print("Caractere já escolhido, use outro.")
                continue
            if P2 == "X" or P2 == "O":
                valido = True
                break
            else:
                print("Caractere inválido para P2, use outro.")
    else:
        print("Caractere inválido para P1, use outro.")
        continue
    if valido == True:
        break



while True:
    quemjoga=0
    while True:
        jogada = input("Jogada: ").upper()
        x = list(jogada)
        if jogada_valida(x[0], x[1]) == 'erro' or len(jogada)!=2:
            print('Jogada invalida, refaça')
            continue
        else:
            if (x[0]=='A' or x[1]=='A') and (x[0]=='1' or x[1]=='1'):
                if quemjoga%2 == 0:
                    linha1[0]=P1
                else:
                    linha1[0]=P2
            elif (x[0]=='B' or x[1]=='B') and (x[0]=='1' or x[1]=='1'):
                if quemjoga % 2 == 0:
                    linha1[1] = P1
                else:
                    linha1[1] = P2
            elif (x[0]=='C' or x[1]=='C') and (x[0]=='1' or x[1]=='1'):
                if quemjoga % 2 == 0:
                    linha1[2] = P1
                else:
                    linha1[2] = P2    
            elif (x[0]=='A' or x[1]=='A') and (x[0]=='2' or x[1]=='2'):
                if quemjoga % 2 == 0:
                    linha2[0] = P1
                else:
                    linha2[0] = P2
            elif (x[0]=='B' or x[1]=='B') and (x[0]=='2' or x[1]=='2'):
                if quemjoga % 2 == 0:
                    linha2[1] = P1
                else:
                    linha2[1] = P2
            elif (x[0]=='C' or x[1]=='C') and (x[0]=='2' or x[1]=='2'):
                if quemjoga % 2 == 0:
                    linha2[2] = P1
                else:
                    linha2[2] = P2
            elif (x[0]=='A' or x[1]=='A') and (x[0]=='3' or x[1]=='3'):
                if quemjoga % 2 == 0:
                    linha3[0] = P1
                else:
                    linha3[0] = P2
            elif (x[0]=='B' or x[1]=='B') and (x[0]=='3' or x[1]=='3'):
                if quemjoga % 2 == 0:
                    linha3[1] = P1
                else:
                    linha3[1] = P2
            elif (x[0]=='C' or x[1]=='C') and (x[0]=='3' or x[1]=='3'):
                if quemjoga % 2 == 0:
                    linha3[2] = P1
                else:
                    linha3[2] = P2
        quemjoga+=1
        tabuleiro(numpontosx, numpontosO, linha1, linha2, linha3)
        resultado=condicao_vitoria(linha1, linha2, linha3) 
        if resultado == 'Vitória do X' or resultado =='Vitória do O':
            print(resultado)
            if resultado =='Vitória do O':
                numpontosO+=1
            else:
                numpontosx+=1
            print() 
            print('Player X   |   Player O')
            print(f'    {numpontosx}            {numpontosO}')

            break
        elif quemjoga==9:
            print('Empate')

    while True:
        continuar = input("Deseja continuar? (S/N): ").upper()
        if continuar == "S" or continuar == "N":
            break
        print("Opção inválida, digite S ou N.")

    if continuar == "N":
        print("Fim de jogo")
        break

    linha1=[' ',' ',' ']
    linha2=[' ',' ',' ']
    linha3=[' ',' ',' ']
    tabuleiro(numpontosx, numpontosO, linha1, linha2, linha3)