entrada = "tabela.txt"
saida = "tabelaLimpa.txt"

with open(entrada, "r", encoding="utf-8") as f:
    linhas = f.readlines()

linhas = linhas[1:] #tirar a primeira linha

resultado = []
for linha in linhas:
    partes = linha.strip().split() # divide pelos espaços
    
    if not partes: #ignora linha vazia
        continue

    partes = partes[1:-1] #tirar primeira e ultima coluna
    
    resultado.append(" ".join(partes))

# salva em um novo arquivo
with open(saida, "w", encoding="utf-8") as f:
    f.write("\n".join(resultado))
print("feito")
