def medias(pares):
    d={}
    for nome,nota in pares:
        if nome not in d:
            d[nome]=[]
        d[nome].append(nota)
    medias={k:sum(v)/len(v) for k,v in d.items()}
    ordenado=sorted(medias.items(), key=lambda x:x[1])
    return ordenado

if __name__=='__main__':
    entrada=[("Ana",8),("Joao",7),("Ana",10),("Bia",9)]
    for nome,media in medias(entrada):
        print(f'{nome}: {media:.2f}')
