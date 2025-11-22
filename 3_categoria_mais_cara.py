def categoria_mais_cara(produtos):
    medias={}
    for cat,precos in produtos.items():
        if len(precos)==0:
            medias[cat]=0
        else:
            medias[cat]=sum(precos)/len(precos)
    vencedor=max(medias.items(), key=lambda x:x[1])
    return vencedor[0],vencedor[1]

if __name__=='__main__':
    produtos={
        "Alimentacao":[12.50,8.99,15.30],
        "Limpeza":[5.20,7.80],
        "Higiene":[10.00,12.00,9.50,14.00]
    }
    cat,media=categoria_mais_cara(produtos)
    print(cat)
    print(f'{media:.2f}')
