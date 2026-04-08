# Contadores de respostas
qtd_excelente = 0
qtd_ruim = 0

# Teste inicial com 10 entrevistados
total_entrevistados = 50

print("--- Pesquisa de Atendimento TudoWeb ---")

for i in range(total_entrevistados):
    print(f"\nEntrevistado nº {i + 1}")
    
    nome = input("Digite o nome: ")
    idade = input("Digite a idade: ")
    
    print("Opinião: 1: EXCELENTE | 2: BOM | 3: RUIM")
    opiniao = input("Digite sua opção: ")

    if opiniao == '1':
        qtd_excelente += 1
    elif opiniao == '3':
        qtd_ruim += 1

print("\n--- Resultado Final ---")
print(f"Quantidade de 'EXCELENTE': {qtd_excelente}")
print(f"Quantidade de 'RUIM': {qtd_ruim}")