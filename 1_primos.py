def is_prime(n):
    if n<2:
        return False
    i=2
    while i*i<=n:
        if n%i==0:
            return False
        i+=1
    return True

def separar(lista):
    primos=[x for x in lista if is_prime(x)]
    nao_primos=[x for x in lista if not is_prime(x)]
    return primos, nao_primos

if __name__=='__main__':
    exemplo=[2,3,4,5,6,17,18,19,20]
    p,np=separar(exemplo)
    print(p)
    print(np)
