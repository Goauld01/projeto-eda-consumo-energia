# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.1
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Análise do consumo de energia elétrica residencial.
#
# ### Objetivos do projeto:
#
# - Realizar o pré-processamento de dados de consumo elétrico com alta granularidade temporal
# - Construir variáveis derivadas com significado físico (engenharia elétrica)
# - Analisar padrões de consumo em diferentes escalas temporais (hora, dia, mês)
# - Identificar relações entre variáveis elétricas (potência, tensão e corrente)
# - Quantificar o consumo não monitorado diretamente pelos sub-medidores
# - Extrair insights sobre comportamento energético residencial
#

# %% [markdown]
# ## Imports

# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# %% [markdown]
# ## Carregamento dos Dados

# %%
BASE = "dados/household_power_consumption.txt"

df = pd.read_csv(BASE, sep=';', low_memory=False)

df.head(5)

# %% [markdown]
# ## Limpeza e Pré-processamento

# %%
#Verificando as informações
df.info()

# %%
# Verificando se há linhas com valores nulos
df[df.isnull().any(axis=1)]

# %%
# limpeza de nan e conversão de tipos
df.replace('?', np.nan, inplace=True)

# Conversãode datetime
df['datetime'] = pd.to_datetime(
    df['Date'] + ' ' + df['Time'],
    dayfirst=True
)
df = df.drop(columns=["Date","Time"])

df = df.astype({
    'Global_active_power': 'float',
    'Global_reactive_power': 'float',
    'Voltage': 'float',
    'Global_intensity': 'float',
    "Sub_metering_1": "float",
    "Sub_metering_2": "float",
    "Sub_metering_3": "float"
})

# Mudança do indíce para datetime para interpolação do dados ausentes
df = df.sort_values('datetime')
df = df.set_index('datetime')

df = df.interpolate(method='time')
df = df.dropna()

# %% [markdown]
# ## Engenharia de Features

# %%
# Colunas para analise agrupada
df['hour'] = df.index.hour
df['day'] = df.index.day
df['month'] = df.index.month
df['weekday'] = df.index.weekday

# %%
# Energia não medida em (Wh)
df['unmeasured_energy'] = (
    (df['Global_active_power'] * 1000 / 60)
    - df['Sub_metering_1']
    - df['Sub_metering_2']
    - df['Sub_metering_3']
)

# Convertendo potência (kW) para energia por minuto (Wh)
df["total_energy_wh"] = df["Global_active_power"] * 1000 / 60

# %% [markdown]
# ## Análise Exploratória

# %%
# Potência média diária
df['Global_active_power'].resample('D').mean().plot(figsize=(12,4))
plt.title("Potência média diária (kW)")
plt.ylabel("Potência [KW]")
plt.xlabel("Data")
plt.show()


# %% [markdown]
# Observa-se um comportamento cíclico ao longo do tempo, indicando sazonalidade no consumo.
#
# - Períodos de maior consumo podem estar associados a condições climáticas (inverno/verão)
# - Existe um padrão relativamente estável, sugerindo uma carga base constante
# - Variações abruptas podem indicar eventos específicos ou uso intensivo pontual

# %%
# Consumo médio diário
df.groupby('hour')['Global_active_power'].mean().plot(figsize=(10,6), kind="bar")
plt.title("Consumo médio por hora")
plt.xlabel("Hora")
plt.ylabel("Consumo médio [Kw]")
plt.show()

# %% [markdown]
# O consumo apresenta um padrão diário bem definido:
#
# - Baixo consumo durante a madrugada (0h–5h)
# - Crescimento a partir da manhã (6h–9h)
# - Pico principal no período noturno (19h–21h)
#
# Isso reflete comportamento típico residencial:
# - uso de iluminação
# - eletrodomésticos
# - atividades domésticas após o expediente

# %%
# Breve descrição estatística da base
pd.options.display.float_format = '{:,.2f}'.format
df.describe()

# %%
# Consumo médio por dia da semana
df.groupby('weekday')['Global_active_power'].mean().plot(figsize=(10,6), kind='bar')
plt.title("Consumo médio por dia da semana")
plt.ylabel("Petência [KW]")
plt.xlabel("Dia da semana")
plt.show()

# %% [markdown]
# Observa-se variação ao longo da semana:
#
# - Finais de semana apresentam maior consumo médio
# - Indica maior permanência dos moradores na residência
# - Durante dias úteis, o consumo é mais distribuído
#
# Esse padrão reforça a influência do comportamento humano no consumo energético

# %%
plt.figure(figsize=(10,6))
sns.boxplot(x='weekday', y='Global_active_power', data=df)
plt.title("Consumo por dia da semana")
plt.ylabel("Potência [KW]")
plt.xlabel("Dia da semana")
plt.show()

# %%
plt.figure(figsize=(10,6))
sns.boxplot(x='month', y='Global_active_power', data=df)
plt.title("Consumo de energia por mês")
plt.ylabel("Potência [KW]")
plt.xlabel("Mês")
plt.show()

# %% [markdown]
# Existe evidência de sazonalidade ao longo dos meses:
#
# - Meses com maior consumo podem estar associados a maior uso de aquecimento ou refrigeração
# - A variabilidade também aumenta em determinados períodos
#
# Isso indica influência de fatores externos, como temperatura ambiente

# %%
# Consumo médio por sub-medidor
df[['Sub_metering_1', 'Sub_metering_2', 'Sub_metering_3']].mean().plot(figsize=(10,6),kind='bar')
plt.title("Consumo médio por sub-medidor")
plt.ylabel("Potência [Wh]")
plt.xlabel("Sub-medidor")
plt.show()

# %% [markdown]
# O Sub_metering_3 apresenta maior consumo médio:
#
# - Representa aquecimento elétrico e ar-condicionado
# - Indica que climatização é o principal driver de consumo
#
# Os demais sub-medidores têm impacto menor, sugerindo consumo mais pontual

# %%
cols = [
    "Global_active_power",
    "Voltage",
    "Global_intensity"
]

plt.figure(figsize=(10,6))
sns.heatmap(df[cols].corr(), annot=True, cmap='coolwarm')
plt.title("Correlação entre variáveis elétricas")
plt.show()

# %% [markdown]
# A análise de correlação mostra:
#
# - Forte correlação entre corrente e potência ativa (comportamento esperado: P = V * I)
# - Correlação negativa entre tensão e corrente
#
# Isso está alinhado com princípios elétricos:
# - aumento da corrente compensa variações de tensão para manter potência

# %%
plt.figure(figsize=(10,6))
sns.scatterplot(data=df, x="Voltage", y="Global_active_power", alpha=0.3)
plt.ylabel("Potência total ativa [Kw]")
plt.xlabel("Tensão [V]")
plt.title("Relação entre Potência x Tensão")
plt.show()

# %%
plt.figure(figsize=(10,6))
sns.scatterplot(data=df, x="Global_intensity", y="Global_active_power", alpha=0.3)
plt.ylabel("Potência total ativa [Kw]")
plt.xlabel("Corrente [A]")
plt.title("Relação entre Corrente x Potência ativa")
plt.show()

# %% [markdown]
# - A relação linear entre corrente e potência confirma comportamento elétrico esperado
# - A relação inversa entre tensão e potência sugere compensação do sistema elétrico
#
# Isso valida a consistência física do dataset

# %%
df.groupby("weekday")[["total_energy_wh","unmeasured_energy"]].mean().plot(figsize=(10,6) ,kind="bar")
plt.title("Consumo de potência não medida por dia da semana")
plt.ylabel("Potência [Wh/min]")
plt.xlabel("Dia da semana")
plt.show()

# %% [markdown]
# A energia não medida representa parcela significativa do consumo total:
#
# - Indica presença de cargas não monitoradas diretamente
# - Pode incluir iluminação, eletrônicos e pequenos dispositivos
#
# Essa variável é importante para análise real de consumo residencial

# %% [markdown]
# # Conclusão
#
# A análise do consumo elétrico residencial revelou padrões consistentes e interpretáveis
# tanto do ponto de vista estatístico quanto físico.
#
# Principais achados:
#
# - Existe um padrão diário bem definido, com pico de consumo no período noturno (19h–21h)
# - O consumo varia ao longo da semana, com maior intensidade nos finais de semana
# - Há evidência clara de sazonalidade mensal, indicando influência de fatores climáticos
# - O sub-medidor 3 (climatização) é o principal responsável pelo consumo energético
# - A energia não medida representa uma fração relevante do consumo total
#
# Do ponto de vista elétrico:
#
# - A forte correlação entre corrente e potência valida a consistência dos dados
# - A relação entre tensão e corrente indica comportamento típico de sistemas elétricos reais
#
# Conclusão geral:
#
# O consumo energético residencial é fortemente influenciado por:
# - comportamento humano (rotina diária e semanal)
# - condições ambientais (sazonalidade)
# - uso de sistemas de climatização
#
# Próximos passos:
#
# - Modelagem preditiva de consumo
# - Detecção de anomalias
# - Previsão de carga elétrica
#
#
