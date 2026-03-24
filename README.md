# 📊 Individual Household Electric Power Consumption

## 📄 Visão Geral

Este projeto realiza a análise de dados de consumo elétrico residencial com granularidade de um minuto, utilizando o dataset Individual Household Electric Power Consumption (UCI Machine Learning Repository).

O foco está em pré-processamento de séries temporais, engenharia de features e análise exploratória, com o objetivo de identificar padrões de consumo energético e preparar os dados para aplicações preditivas.

🎯 Objetivo
Processar dados de alta frequência temporal (minuto a minuto)
Aplicar técnicas de limpeza e interpolação em séries temporais
Criar variáveis derivadas com significado físico (engenharia elétrica)
Analisar padrões de consumo em diferentes escalas temporais (hora, dia, mês)
Identificar relações entre variáveis elétricas
Preparar dados para modelagem preditiva

## 📁 Sobre o Dataset

O conjunto de dados contém medições elétricas coletadas entre 2006 e 2010, registradas a cada minuto em uma residência localizada na França.

Inclui:

Potência ativa e reativa
Tensão elétrica
Corrente elétrica
Três sub-medidores de energia

## ⚡ Feature Engineering

Cálculo da Energia Não Medida

A energia consumida por equipamentos não monitorados diretamente é calculada por:

(global_active_power \* 1000 / 60)

- sub_metering_1
- sub_metering_2
- sub_metering_3

Essa variável representa cargas como iluminação, eletrônicos e outros dispositivos não rastreados individualmente.
Subtrair os sub-meterings remove o consumo da:

- cozinha
- lavanderia
- aquecedor/ar-condicionado

O resultado representa a energia consumida por outros equipamentos da casa, como:

- iluminação
- TV
- computadores
- entre outros

## 📄 Dicionário de Variáveis

- `date` — formato **dd/mm/yyyy**
- `time` — formato **hh:mm:ss**
- `global_active_power` — potência ativa média por minuto (**kW**)
- `global_reactive_power` — potência reativa média por minuto (**kW**)
- `voltage` — tensão média por minuto (**V**)
- `global_intensity` — corrente média por minuto (**A**)
- `sub_metering_1` — cozinha (**Wh**)
- `sub_metering_2` — lavanderia (**Wh**)
- `sub_metering_3` — aquecedor elétrico e ar-condicionado (**Wh**)

## 🧹 Pipeline de Dados

O pipeline de processamento inclui:

Conversão de Date e Time para datetime
Definição de índice temporal (DatetimeIndex)
Ordenação temporal dos dados
Tratamento de valores faltantes via interpolação temporal
Conversão de variáveis para tipo numérico
Criação de features:
hour, day, weekday, month
total_energy_wh
unmeasured_energy

## 📊 Análise Exploratória

As análises foram conduzidas em múltiplas escalas temporais:

Potência média diária (resample)
Consumo médio por hora
Consumo por dia da semana
Distribuição mensal (sazonalidade)
Comparação entre sub-medidores
Matriz de correlação entre variáveis elétricas
Relação entre potência, tensão e corrente

## 📁 Estrutura do Projeto

.
├── dados/
│ └── household_power_consumption.txt
├── analise_consumo_energia.ipynb
├── analise_consumo_energia.py
├── insights.md
└── README.md

## 📌 Insights

Os principais insights extraídos da análise estão documentados em:
👉 insights.md

## 🚀 Próximos Passos

Modelagem preditiva de consumo energético
Detecção de anomalias em séries temporais
Previsão de carga elétrica
Desenvolvimento de dashboard interativo

## 📦 Fonte dos Dados

UCI Machine Learning Repository
Individual Household Electric Power Consumption Dataset
