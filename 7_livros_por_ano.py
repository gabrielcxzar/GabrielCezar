def agrupar_por_ano(livros):
    d={}
    for l in livros:
        ano=l['ano']
        if ano not in d:
            d[ano]=[]
        d[ano].append(l)
    resultado=[]
    for ano in sorted(d.keys()):
        precos=[x['preco'] for x in d[ano]]
        media=sum(precos)/len(precos)
        titulos=[x['titulo'] for x in d[ano]]
        resultado.append((ano,titulos,media))
    return resultado

if __name__=='__main__':
    livros=[
        {"titulo":"A","ano":2020,"preco":45},
        {"titulo":"B","ano":2024,"preco":80},
        {"titulo":"C","ano":2020,"preco":50},
        {"titulo":"D","ano":2022,"preco":40}
    ]
    for ano,titulos,media in agrupar_por_ano(livros):
        print(ano)
        print(titulos)
        print(f'{media:.2f}')
