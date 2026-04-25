import time

print("==================================================")
print("      SISTEMA ESPECIALISTA: CORRETOR DIGITAL      ")
print("==================================================")
print("Responda com o NÚMERO da opção desejada.\n")

# NÍVEL 1: A Pergunta Principal (Tronco da árvore)
print("PERGUNTA 1: Qual a finalidade principal?")
print("[1] Residencial")
print("[2] Comercial / Investimento")
finalidade = input("Sua resposta: ")
print("-" * 40)

# ==========================================
# CAMINHO 1: RESIDENCIAL (Galho de cima)
# ==========================================
if finalidade == '1':
    print("PERGUNTA 2: Prefere qual estrutura?")
    print("[1] Casa")
    print("[2] Apartamento")
    estrutura = input("Sua resposta: ")
    print("-" * 40)

    # Sub-caminho: CASA
    if estrutura == '1':
        print("PERGUNTA 3: Qual a faixa de orçamento?")
        print("[1] Alto padrão")
        print("[2] Econômico")
        orcamento = input("Sua resposta: ")
        
        if orcamento == '1':
            resultado = "Casa em Condomínio Fechado"
        elif orcamento == '2':
            resultado = "Casa de Rua Geminada"

    # Sub-caminho: APARTAMENTO
    elif estrutura == '2':
        print("PERGUNTA 3: Qual a localização desejada?")
        print("[1] Beira mar")
        print("[2] Centro")
        localizacao = input("Sua resposta: ")
        
        if localizacao == '1':
            resultado = "Apartamento com Vista para o Mar (ótimo para regiões litorâneas)"
        elif localizacao == '2':
            resultado = "Apartamento Central"

# ==========================================
# CAMINHO 2: COMERCIAL / INVESTIMENTO (Galho de baixo)
# ==========================================
elif finalidade == '2':
    print("PERGUNTA 2: O que você procura?")
    print("[1] Construir do Zero")
    print("[2] Imóvel pronto")
    procura = input("Sua resposta: ")
    print("-" * 40)

    # Sub-caminho: CONSTRUIR DO ZERO
    if procura == '1':
        print("PERGUNTA 3: Onde seria o local?")
        print("[1] Área urbana")
        print("[2] Área rural")
        local = input("Sua resposta: ")
        
        if local == '1':
            resultado = "Lote Urbano"
        elif local == '2':
            resultado = "Sítio / Chácara"

    # Sub-caminho: IMÓVEL PRONTO
    elif procura == '2':
        print("PERGUNTA 3: Qual o tamanho da operação?")
        print("[1] Pequena / Média")
        print("[2] Grande / Logística")
        tamanho = input("Sua resposta: ")
        
        if tamanho == '1':
            resultado = "Sala Comercial"
        elif tamanho == '2':
            resultado = "Galpão Industrial"

# ==========================================
# O RESULTADO FINAL
# ==========================================
print("\nAnalisando as regras do sistema...")
time.sleep(2) 
print("\n=> RESULTADO ENCONTRADO: Recomendamos um(a) **", resultado, "**")
print("==================================================")