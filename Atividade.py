'1º'
def conversor_temperatura(celsius):
    """
    Converte temperatura de Celsius para Fahrenheit.

    Parâmetros:
        celsius (float): temperatura em graus Celsius.

    Retorna:
        float: temperatura convertida para Fahrenheit.
    """
    fahrenheit = celsius * (9/5) + 32
    return fahrenheit
temp_celsius = 25
temp_fahrenheit = conversor_temperatura(temp_celsius)
print(f'{temp_celsius}°C é igual a{temp_fahrenheit}°F')

'2º'
def calcular_juros(valor, taxa, meses):
    """
    Calcula o montante final de um investimento com juros simples.

    Parâmetros:
        valor (float): valor inicial investido.
        taxa (float): taxa de juros ao mês (em %).
        meses (int): tempo em meses.

    Retorna:
        float: valor final após a aplicação dos juros.
    """
    taxa_decimal = taxa / 100
    juros = valor * taxa_decimal * meses

    montante = valor + juros
    return montante

valor_inicial = 1000.00
taxa_juros = 2.0
tempo_meses = 6
valo_final = calcular_juros(valor_inicial, taxa_juros, tempo_meses)
print(f'Com um investimento de R$ {valor_inicial:.2f} a uma taxa de {taxa_juros}% por{tempo_meses} meses, o final será de R${valo_final:.2f}')

'3º'
def agenda(nome, telefone):
    """
    Formata um contato para exibição.

    Parâmetros:
        nome (str): nome do contato.
        telefone (str): número de telefone.

    Retorna:
        str: contato formatado.
    """
    string_formatada = f'Contato: {nome} - {telefone}'
    return string_formatada

nome_contato = 'Maria Silva'
telefone_contato = '88888-8888'
contato = agenda(nome_contato, telefone_contato)
print(contato)

'4º'
def calorias_por_refeição(prato, quantidade):
    """
    Calcula a quantidade total de calorias consumidas.

    Parâmetros:
        prato (str): nome do prato.
        quantidade (int): número de porções.

    Retorna:
        int | str: calorias totais ou mensagem de erro.
    """
    caloria_por_porção = {
        'salada': 150,
        'frango grelhado': 300,
        'macarrão': 450
    }

    prato_lower = prato.lower()
    
    if prato_lower in caloria_por_porção:
        calorias_poção = caloria_por_porção[prato_lower]
        calorias_totais = calorias_poção * quantidade
        return calorias_totais
    else:
        return f'Erro: prato {prato} não encontrado na tabela de calorias'
    
prato_selecionado = 'frango grellhado'
num_porção = 2
calorias_consumidas = calorias_por_refeição(prato_selecionado, num_porção)
print(f'{num_porção} porções de {prato_selecionado} tem um total de {calorias_consumidas} calorias')

'5º'
def tempo_playlist(musicas):
    """
    Soma as durações das músicas de uma playlist.

    Parâmetros:
        musicas (list[float]): lista de durações das músicas em minutos.

    Retorna:
        float: tempo total da playlist em minutos.
    """
    tempo_total = sum(musicas)
    return tempo_total

durações = [3.5, 4.0, 2.5, 5.0]
tempo_total_minutos = tempo_playlist(durações)
print(f'As durações das musicas são: {durações} minutos.')
print(f'O tempo total da playlist é de {tempo_total_minutos}minutos')
