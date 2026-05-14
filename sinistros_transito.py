import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Criando DataFrame com as bases de dados de 2024 e 2025
df_2025 = pd.read_csv('datatran2025.csv', encoding='iso-8859-1', sep=';')
df_2025['ano'] = '2025'
df_2024 = pd.read_csv('datatran2024.csv', encoding='iso-8859-1', sep=';')
df_2024['ano'] = '2024'
df_2023 = pd.read_csv('datatran2023.csv', encoding='iso-8859-1', sep=';')
df_2023['ano'] = '2023'
df_2022 = pd.read_csv('datatran2022.csv', encoding='iso-8859-1', sep=';')
df_2022['ano'] = '2022'
df_2021 = pd.read_csv('datatran2021.csv', encoding='iso-8859-1', sep=';')
df_2021['ano'] = '2021'
df_2020 = pd.read_csv('datatran2020.csv', encoding='iso-8859-1', sep=';')
df_2020['ano'] = '2020'

#Concatenando os dataframes para facilitar
df_completo = pd.concat([df_2020, df_2021, df_2022, df_2023, df_2024, df_2025], ignore_index=True)

#Filtrando variaveis de interesse
colunas_interesse = ['ano', 'data_inversa', 'municipio', 'causa_acidente', 'fase_dia', 'condicao_metereologica', 'mortos', 'pessoas', 'veiculos']

df_estudo = df_completo[colunas_interesse].copy()

df_estudo['data_inversa'] = pd.to_datetime(df_estudo['data_inversa'], errors='coerce')
df_estudo['mes'] = df_estudo['data_inversa'].dt.month

#=============================================================================
#====ESTATISTICA DESCRITIVA BASICA====
print('ESTATISTICA DESCRITIVA BASICA(2020-2025)')
print('========================================')

#resumo numerico
print('Resumo das variaveis quantitativas: ')
print(df_estudo.describe())

#Causa mais frequente(Moda)
moda_acidente = df_estudo['causa_acidente'].mode()[0]
print(f'A causa mais frequente de acidentes eh: {moda_acidente}')

#Acidentes por mes(Global)
acidentes_por_mes = df_estudo['mes'].value_counts(ascending=False)
print('Ranking de acidentes por mês:')
print(acidentes_por_mes.head(5))

#cidade com mais acidentes
cidades_ranking = df_estudo['municipio'].value_counts().head(10)
print('Top 10 cidades com mais acidentes (2020-2025)')
print(cidades_ranking)

#=============================================================================
#==== Agrupamentos e probabilidade ====
print('AGRUPAMENTOS E PROBABILIDADE')
print('============================')

# Media de mortos por fase do dia
media_fase_dia = df_estudo.groupby('fase_dia')['mortos'].mean().sort_values(ascending=False)
print('Media de mortos por acidente de acordo com a fase do dia:')
print(media_fase_dia)

#Total de pessoas envolvidas por condição metereologica
pessoas_por_clima = df_estudo.groupby('condicao_metereologica')['pessoas'].sum().sort_values(ascending=False)
print('Total de pessoas envolvidas por condição metereologica: ')
print(pessoas_por_clima.head(5))

#Probabilidade de acidente fatal
total_acidentes = len(df_estudo)
acidentes_fatais = len(df_estudo[df_estudo['mortos'] > 0])
prob_fatal = (acidentes_fatais / total_acidentes) * 100
print(f'Probabilidade de um acidente ser fatal: {prob_fatal}%')
print('TOTAL DE ACIDENTES DE 2020 A 2025: ',total_acidentes)

#=============================================================================
#Visualização e gráficos
print('\nGerando gráfico de barras:')

#configurando o tamanho da imagem
plt.figure(figsize=(10,6))

#criando o grafico de barras(countplot conta automaticamente as linhas/acidentes)
grafico_barras = sns.countplot(x='ano', data=df_estudo, palette='viridis')

#titulo
plt.title('Evolução do total de acidentes de transito', fontsize=15, fontweight='bold')

#nome que vai aparecer no eixo x
plt.xlabel('Ano do acidente', fontsize=12, fontweight='bold')

#nome que vai aparecer no eixo y
plt.ylabel('Quantidade total de acidentes', fontsize=12, fontweight='bold')


#adicionando os numeros exatos no topo de cada barra 
for p in grafico_barras.patches:
    grafico_barras.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height()), ha='center', va='center', xytext=(0, 8), textcoords='offset points', fontsize=11)

#retirando a linha de grade vertical para deixar mais limpo
plt.grid(axis='y', linestyle='--', alpha=0.5)

#ajusta as margens para garantir que o nome do eixo y nao fique cortado
plt.tight_layout()
#exibir o grafico
plt.show()
#=============================================================================
#Analise de comportamento (2020 até 2024)
print('Comparacao de causas: pandemia (2020) vs pico (2024)')

#filtrando e contando as causas apenas para o ano de 2020
print('Causas de acidente em 2020:')
causas_2020 = df_estudo[df_estudo['ano'] == '2020']['causa_acidente'].value_counts().head(5)
print(causas_2020)

#filtrando e contando as causas apenas para o ano de 2024
print('Causas acidentes de 2024')
causas_2024 = df_estudo[df_estudo['ano'] == '2024']['causa_acidente'].value_counts().head(5)
print(causas_2024)

# ==========ANÁLISE DE COMPORTAMENTO E GRÁFICOS (2020 vs 2024)==========
print("\n" + "="*50)
print("EVOLUÇÃO DA PRINCIPAL CAUSA DE ACIDENTE (2020 - 2025)")
print("="*50)

# Lista para armazenar os resultados ano a ano
dados_causas = []

# Pegamos todos os anos que existem na base e colocamos em ordem
anos_ordenados = sorted(df_estudo['ano'].unique())

# Loop passando por cada ano
for ano in anos_ordenados:
    # Filtra apenas os dados daquele ano específico
    df_ano = df_estudo[df_estudo['ano'] == ano]
    
    # Pega a causa número 1 (o index[0]) e a quantidade de vezes que ocorreu (values[0])
    top_causa = df_ano['causa_acidente'].value_counts().index[0]
    quantidade = df_ano['causa_acidente'].value_counts().values[0]
    
    # Guarda na nossa lista
    dados_causas.append({'Ano': ano, 'Causa_Principal': top_causa, 'Quantidade': quantidade})
# Transforma a lista em um DataFrame novo para facilitar o gráfico
df_top_causas = pd.DataFrame(dados_causas)

# Imprime a tabelinha no terminal para conferir os números
print("\nTabela com a Causa Número 1 de cada ano:")
print(df_top_causas)

# ---GERANDO O GRÁFICO COMPARATIVO---
print("\nGerando Gráfico da Principal Causa por Ano...")
plt.figure(figsize=(12, 6))

# O truque aqui é o "hue='Causa_Principal'". Ele faz com que o Seaborn 
# crie uma cor diferente para cada causa diferente que ele encontrar.
# O 'dodge=False' garante que a barra fique centralizada no ano.
grafico_causas = sns.barplot(x='Ano', y='Quantidade', hue='Causa_Principal', 
                             data=df_top_causas, dodge=False, palette='Set1')

# Títulos e Eixos em Negrito para a apresentação
plt.title('Evolução da Principal Causa de Acidentes (2020 - 2025)', fontsize=15, fontweight='bold')
plt.xlabel('Ano', fontsize=12, fontweight='bold')
plt.ylabel('Quantidade de Ocorrências', fontsize=12, fontweight='bold')

# Adicionando os números exatos no topo de cada barra
for p in grafico_causas.patches:
    altura = p.get_height()
    # O Seaborn cria barras "invisíveis" (altura nula) por causa do hue, o IF ignora elas
    if altura > 0: 
        grafico_causas.annotate(f'{int(altura)}', 
                                (p.get_x() + p.get_width() / 2., altura), 
                                ha='center', va='center', 
                                xytext=(0, 8), textcoords='offset points',
                                fontsize=11, fontweight='bold')

# Ajustando a legenda para ela não ficar desenhada em cima das suas barras
plt.legend(title='Causa Principal Registrada', bbox_to_anchor=(1.05, 1), loc='upper left')

# Grades de fundo
plt.grid(axis='y', linestyle='--', alpha=0.5)

# O tight_layout é vital aqui porque a legenda foi jogada para fora do gráfico
plt.tight_layout()
plt.show()

# ==========ANÁLISE DE CONSCIENTIZAÇÃO: O IMPACTO DO ÁLCOOL==========
print("\n" + "="*50)
print("ANÁLISE DE CONSCIENTIZAÇÃO: ÁLCOOL AO VOLANTE")
print("="*50)

# Separando os acidentes: Com Álcool vs Sem Álcool
# O str.contains procura a palavra (com ou sem acento, maiúscula ou minúscula)
filtro_alcool = df_estudo['causa_acidente'].str.contains('álcool|alcool', case=False, na=False)

df_alcool = df_estudo[filtro_alcool]
df_sem_alcool = df_estudo[~filtro_alcool] # O símbolo ~ significa "o contrário" (sem álcool)

# Calculando a Letalidade (Qual a chance de ter pelo menos 1 morto?)
# Chance no acidente SEM álcool
total_sem_alcool = len(df_sem_alcool)
fatais_sem_alcool = len(df_sem_alcool[df_sem_alcool['mortos'] > 0])
taxa_sem_alcool = (fatais_sem_alcool / total_sem_alcool) * 100

# Chance no acidente COM álcool
total_alcool = len(df_alcool)
fatais_alcool = len(df_alcool[df_alcool['mortos'] > 0])
taxa_alcool = (fatais_alcool / total_alcool) * 100

print(f"\nTaxa de Letalidade em acidentes SEM álcool: {taxa_sem_alcool:.2f}%")
print(f"Taxa de Letalidade em acidentes COM álcool: {taxa_alcool:.2f}%")

fator_risco = taxa_alcool / taxa_sem_alcool
print(f"CONCLUSÃO: Um acidente com álcool é {fator_risco:.1f} vezes mais letal do que um acidente comum!")


# ---GRÁFICO DE EVOLUÇÃO (ÁLCOOL 2020 - 2025)---
print("\nGerando Gráfico de Acidentes com Álcool...")
plt.figure(figsize=(10, 5))

# Contando os acidentes com álcool por ano e ordenando os anos
evolucao_alcool = df_alcool['ano'].value_counts().sort_index()

# Criando um gráfico de linha com marcadores para dar um tom de "alerta"
plt.plot(evolucao_alcool.index, evolucao_alcool.values, marker='o', color='darkred', linewidth=3, markersize=8)

plt.title('Evolução dos Acidentes Causados por Álcool (2020 - 2025)', fontsize=14, fontweight='bold', color='darkred')
plt.xlabel('Ano', fontsize=12, fontweight='bold')
plt.ylabel('Quantidade de Acidentes', fontsize=12, fontweight='bold')

# Colocando os números nos pontos do gráfico
for x, y in zip(evolucao_alcool.index, evolucao_alcool.values):
    plt.annotate(f'{y}', (x, y), textcoords="offset points", xytext=(0,10), ha='center', fontweight='bold')

plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()

# ==========GRÁFICOS ADICIONAIS: MESES E CIDADES==========
print("\n" + "="*50)
print("GERANDO GRÁFICOS: TOP 5 MESES E TOP 10 CIDADES")
print("="*50)

# ---GRÁFICO DISTRIBUIÇÃO DE ACIDENTES POR MÊS (ORDEM CRONOLÓGICA)---
print("\nGerando Gráfico dos Meses (Ordem de Jan a Dez)...")

plt.figure(figsize=(10, 10))

# Ordenando os dados cronologicamente (Mês 1 ao 12)
dados_pizza_ordenados = acidentes_por_mes.sort_index()

# Traduzindo para os nomes dos meses
mapa_meses = {1:'Jan', 2:'Fev', 3:'Mar', 4:'Abr', 5:'Mai', 6:'Jun', 
              7:'Jul', 8:'Ago', 9:'Set', 10:'Out', 11:'Nov', 12:'Dez'}
labels_pizza = [mapa_meses[m] for m in dados_pizza_ordenados.index]

# Lógica para destacar (explode) o mês com MAIS acidentes
mes_campeao = dados_pizza_ordenados.idxmax() # Descobre o número do mês com mais acidentes
posicao_campeao = list(dados_pizza_ordenados.index).index(mes_campeao) # Acha a posição dele na lista

# Cria a lista de separação: coloca 0.1 na posição do campeão e 0 no resto
separacao = [0.1 if i == posicao_campeao else 0 for i in range(12)]

# Paleta de cores em tons pastéis
cores = sns.color_palette('pastel', 12)

#Criando a pizza com Sentido Horário
plt.pie(dados_pizza_ordenados.values, 
        labels=labels_pizza, 
        autopct='%1.1f%%', 
        startangle=90,          # Começa exatamente no topo (12 horas)
        counterclock=False,     # Desenha no Sentido Horário!
        colors=cores, 
        explode=separacao, 
        shadow=True, 
        pctdistance=0.82,
        textprops={'fontsize': 11, 'fontweight': 'bold'})

# Desenhando o círculo branco no meio para formar a "Rosca"
centro_branco = plt.Circle((0,0), 0.60, fc='white')
fig = plt.gcf()
fig.gca().add_artist(centro_branco)

# Título
plt.title('Distribuição Anual de Acidentes por Mês (2020 - 2025)', fontsize=16, fontweight='bold', y=1.02)

plt.tight_layout()
plt.show()

# ---GRÁFICO TOP 10 CIDADES COM MAIS ACIDENTES---
plt.figure(figsize=(12, 6))

# Usamos y=index (nome da cidade) e x=values (quantidade) para fazer barras deitadas
grafico_cidades = sns.barplot(y=cidades_ranking.index, x=cidades_ranking.values, palette='Reds_r')

plt.title('Top 10 Cidades com Mais Acidentes (2020 - 2025)', fontsize=14, fontweight='bold')
plt.xlabel('Quantidade de Acidentes', fontsize=12, fontweight='bold')
plt.ylabel('Município', fontsize=12, fontweight='bold')

# Adicionando os números ao lado das barras (a lógica muda um pouquinho no eixo X e Y)
for p in grafico_cidades.patches:
    grafico_cidades.annotate(f'{int(p.get_width())}', 
                             (p.get_width(), p.get_y() + p.get_height() / 2.), 
                             ha='left', va='center', xytext=(5, 0), 
                             textcoords='offset points', fontsize=10, fontweight='bold')

plt.grid(axis='x', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()

#=========Grafico para as variaveis==========
#Para Causas acidentes
print("\nGerando Gráfico de Causas de Acidentes...")
plt.figure(figsize=(10, 6))

# Pegando as 10 principais causas
top10_causas = df_estudo['causa_acidente'].value_counts().head(10)

# Criando o gráfico de barras horizontais
sns.barplot(x=top10_causas.values, y=top10_causas.index, palette='viridis')

plt.title('Top 10 Principais Causas de Acidentes (2020-2025)', fontsize=14, fontweight='bold')
plt.xlabel('Quantidade de Acidentes', fontsize=12)
plt.ylabel('Causa do Acidente', fontsize=12)
plt.tight_layout()
plt.show()

#========Fase do dia e condicao meteorologica===========
print("\nGerando Gráficos de Fase do Dia e Condição Meteorológica...")
fig, axes = plt.subplots(1, 2, figsize=(14, 5)) # Cria 2 gráficos lado a lado

# Gráfico 1: Fase do Dia
fase_dia_counts = df_estudo['fase_dia'].value_counts()
sns.barplot(x=fase_dia_counts.index, y=fase_dia_counts.values, ax=axes[0], palette='Blues_r')
axes[0].set_title('Acidentes por Fase do Dia', fontsize=12, fontweight='bold')
axes[0].tick_params(axis='x', rotation=45)

# Gráfico 2: Condição Meteorológica 
clima_counts = df_estudo['condicao_metereologica'].value_counts().head(5)
sns.barplot(x=clima_counts.index, y=clima_counts.values, ax=axes[1], palette='Oranges_r')
axes[1].set_title('Top 5 Condições Meteorológicas', fontsize=12, fontweight='bold')
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

#===========Pessoas veiculos e mortos===========
print("\nGerando Gráficos Agrupados das Variáveis Quantitativas...")
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

#Ajustando os dados (Agrupando valores muito altos em uma categoria final)
veiculos_agrupado = df_estudo['veiculos'].clip(upper=4).replace({4: '4+'}).astype(str)
pessoas_agrupada = df_estudo['pessoas'].clip(upper=5).replace({5: '5+'}).astype(str)
mortos_agrupado = df_estudo['mortos'].clip(upper=2).replace({0: '0', 1: '1', 2: '2+'}).astype(str)

#Gráfico de Veículos
sns.countplot(x=veiculos_agrupado, order=['1', '2', '3', '4+'], ax=axes[0], palette='Blues')
axes[0].set_title('Veículos por Acidente', fontsize=12, fontweight='bold')
axes[0].set_xlabel('Quantidade de Veículos')
axes[0].set_ylabel('Total de Ocorrências')

#Gráfico de Pessoas
sns.countplot(x=pessoas_agrupada, order=['1', '2', '3', '4', '5+'], ax=axes[1], palette='Greens')
axes[1].set_title('Pessoas Envolvidas', fontsize=12, fontweight='bold')
axes[1].set_xlabel('Quantidade de Pessoas')
axes[1].set_ylabel('')

#Gráfico de Mortos
sns.countplot(x=mortos_agrupado, order=['0', '1', '2+'], ax=axes[2], palette='Reds')
axes[2].set_title('Vítimas Fatais por Acidente', fontsize=12, fontweight='bold')
axes[2].set_xlabel('Quantidade de Mortos')
axes[2].set_ylabel('')

#Otimizando o layout
plt.tight_layout()
plt.show()

