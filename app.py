def calcular_imc(peso, altura):
    """Calcula o IMC e retorna o valor e a classificação."""
    imc = peso / (altura ** 2)
    
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif 18.5 <= imc < 25:
        classificacao = "Peso normal"
    elif 25 <= imc < 30:
        classificacao = "Sobrepeso"
    elif 30 <= imc < 35:
        classificacao = "Obesidade Grau I"
    elif 35 <= imc < 40:
        classificacao = "Obesidade Grau II"
    else:
        classificacao = "Obesidade Grau III (Mórbida)"
        
    return round(imc, 2), classificacao

def executar():
    print("--- CALCULADORA DE IMC ---")
    
    try:
        # Entrada de dados
        peso = float(input("Digite seu peso (kg): ").replace(',', '.'))
        altura = float(input("Digite sua altura (m): ").replace(',', '.'))
        
        # Processamento
        resultado_imc, status = calcular_imc(peso, altura)
        
        # Saída de dados
        print("-" * 26)
        print(f"Seu IMC é: {resultado_imc}")
        print(f"Classificação: {status}")
        print("-" * 26)
        
    except ValueError:
        print("Erro: Por favor, digite apenas números válidos para peso e altura.")

if __name__ == "__main__":
    executar()