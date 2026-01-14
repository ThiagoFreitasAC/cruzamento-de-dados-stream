catalogo = [
    [10, "The Matrix", "Sci-Fi", 15.0],
    [20, "Interstellar", "Sci-Fi", 20.0],
    [30, "The Godfather", "Drama", 10.0],
    [40, "Toy Story", "Animation", 5.0],    
    [50, "Inception", "Sci-Fi", 18.0]
]
visualizacoes = [
    [101, 10, 120, "Smart TV"],
    [102, 20, 160, "Smartphone"],
    [101, 50, 45, "Laptop"],
    [103, 30, 175, "Smart TV"],
    [104, 10, 110, "Smart TV"],
    [102, 40, 80, "Smartphone"],
    [105, 99, 10, "Tablet"]
]
temas=[i[2] for i in catalogo]
temas=list(set(temas))
print(temas)
dici={}
for i in temas:
   dici[i] = {"filmes_vistos": 0, "total_minutos": 0, "receita":0} 
print(dici)



"""Criando um dicionário auxiliar para busca rápida (O(1))"""
catalogo_dict = {filme[0]: filme for filme in catalogo}
print(catalogo_dict,"\n")

for visualizacao in visualizacoes:
    id_do_filme = visualizacao[1]
    
    if id_do_filme not in catalogo_dict:
        print(f"Erro de integridade: Filme {id_do_filme} não encontrado (Visualização: \n {visualizacao}).")
    else:
        
        dados_filme = catalogo_dict[id_do_filme]
        genero = dados_filme[2]
        valor = dados_filme[3]
        minutos = visualizacao[2]
        
        """Somando estatísticas"""
        dici[genero]['filmes_vistos'] += 1
        dici[genero]['total_minutos'] += minutos
        dici[genero]['receita'] += valor

for genero, dados in dici.items():
    print(f"{genero}: {dados}")
