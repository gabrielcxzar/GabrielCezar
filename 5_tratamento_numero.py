def tratar(s):
    try:
        v=float(s)
    except:
        print('Erro: entrada nao e numero')
        return
    if v.is_integer():
        n=int(v)
        if n%2==0:
            print('Inteiro par')
        else:
            print('Inteiro impar')
    else:
        inteiro=int(v)
        frac=abs(v-inteiro)
        frac_str=str(frac).lstrip('0')
        print('Parte inteira:',inteiro)
        print('Parte decimal:',frac_str)

if __name__=='__main__':
    s=input('Digite um numero: ')
    tratar(s)
