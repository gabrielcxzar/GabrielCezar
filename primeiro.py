def is_prime(n):
    if n<2:
        return False
    i=2
    while i*i<=n:
        if n%i==0:
            return False
        i+=1
    return True

if __name__=='__main__':
    nums_input=input('Digite numeros inteiros separados por espaco: ')
    try:
        nums=[int(x) for x in nums_input.split()]
    except:
        print('Entrada invalida')
        exit()
    primos=[x for x in nums if is_prime(x)]
    nao_primos=[x for x in nums if not is_prime(x)]
    print('Primos:',primos)
    print('Nao primos:',nao_primos)
