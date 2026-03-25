from datetime import datetime


def calcular_montante(capital, taxa_juros, meses):
    taxa = taxa_juros / 100  
    montante = capital * (1 + taxa) ** meses
    return montante

try:
    
    input('"Resumo do investimento:')
    tipo = input("Escolha seu tipo de investimento: ")
    capital = float(input("Capital inicial(R$): "))
    taxa_juros = float(input("taxa de juros mensal(%): "))
    meses = int(input("Quantidade de meses: "))

    
    data_aplicacao = datetime.now()

    from datetime import datetime, timedelta

    data_vencimento = data_aplicacao + timedelta(days=30 * meses)



    montante = calcular_montante(capital, taxa_juros, meses)


    print("\n===== RESULTADO =====")
    print(f"Tipo de investimento: CDB ou LCI {tipo}")
    print(f"Capital inicial: R$ {capital:.2f}")
    print(f"Taxa de juros: {taxa_juros:.2f}% ao mês")
    print(f"Prazo: {meses} meses")
    print(f"Montante final: R$ {montante:.2f}")
    print(f"Data da aplicação: {data_aplicacao.strftime('%d/%m/%Y')}")
    print(f"Data de vencimento: {data_vencimento.strftime('%d/%m/%Y')}")

except ValueError:
    print("Erro: Por favor, digite valores numéricos válidos para capital, taxa e meses.")

    