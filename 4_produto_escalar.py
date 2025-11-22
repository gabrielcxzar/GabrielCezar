def produto_escalar(a,b):
    if len(a)!=len(b):
        raise ValueError('Vetores de tamanho diferente')
    total=0
    for x,y in zip(a,b):
        total+=x*y
    return total

if __name__=='__main__':
    A=input('Digite elementos do vetor A separados por espaco: ')
    B=input('Digite elementos do vetor B separados por espaco: ')
    try:
        a=[int(x) for x in A.split()]
        b=[int(x) for x in B.split()]
    except:
        print('Entrada invalida')
        exit()
    try:
        print(produto_escalar(a,b))
    except Exception as e:
        print('Erro:',e)
