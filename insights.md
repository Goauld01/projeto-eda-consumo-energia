# 📊 Insights — Consumo de Energia Residencial

## 🔍 Principais descobertas

### ⏰ Padrão diário de consumo

O consumo energético apresenta comportamento cíclico ao longo do dia:

- Baixo consumo durante a madrugada (0h–5h)
- Crescimento a partir da manhã (6h–9h)
- Pico principal no período noturno (18h–22h)

Esse padrão está diretamente associado à rotina residencial, com maior uso de equipamentos elétricos no período pós-expediente.

---

### 📅 Variação semanal

- Finais de semana apresentam maior consumo médio
- Indica maior permanência dos moradores na residência
- Dias úteis apresentam consumo mais distribuído

👉 Evidência clara da influência do comportamento humano no consumo energético.

---

### 🌡️ Sazonalidade mensal

- Existe variação significativa ao longo dos meses
- Períodos de maior consumo estão associados ao uso de climatização (aquecimento/ar-condicionado)
- A variabilidade também aumenta em determinados meses

👉 O consumo não é apenas comportamental, mas também ambiental.

---

### 🔌 Sub-medidores e composição do consumo

- O `Sub_metering_3` apresenta maior consumo médio
- Representa sistemas de climatização (principal driver de consumo)

👉 Climatização é o fator dominante no consumo energético residencial.

---

### ⚡ Energia não medida

- A energia não monitorada diretamente representa parcela relevante do consumo total
- Inclui cargas como:
  - iluminação
  - eletrônicos
  - pequenos dispositivos

👉 Indica que parte significativa do consumo não está sendo explicitamente rastreada.

---

### 🔗 Relações elétricas (consistência física)

- Forte correlação entre corrente (`Global_intensity`) e potência ativa
- Relação negativa entre tensão e corrente

👉 Comportamento consistente com princípios elétricos (P ≈ V × I)

Isso valida a qualidade e confiabilidade dos dados.

---

## 🎯 Implicações práticas

- O consumo energético pode ser otimizado atuando nos horários de pico (principalmente à noite)
- Sistemas de climatização devem ser foco de eficiência energética
- Monitoramento adicional pode reduzir incerteza sobre consumo não medido
- Padrões identificados podem ser utilizados para previsão de demanda

---

## 🚀 Próximos passos

- Desenvolvimento de modelos preditivos de consumo (Random Forest, LSTM)
- Detecção de anomalias para identificar consumo irregular
- Previsão de carga energética em diferentes horizontes temporais
- Criação de dashboards para monitoramento em tempo real
