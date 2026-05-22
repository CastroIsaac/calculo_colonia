# Sistema de Gerenciamento Inteligente da Colônia (SGIC)

Este sistema foi desenvolvido como projeto integrador da disciplina, unindo conceitos de Estruturas de Dados, Lógica de Programação e Modelagem Matemática para automatizar a eficiência energética de uma colônia espacial habitada.

## Funcionalidades

1. **Organização Hierárquica de Dados:** Armazenamento estruturado usando dicionários nativos do Python representam a infraestrutura da colônia (Sistema Energético, Suporte à Vida e Subsistemas Não Essenciais).
2. **Modelo Preditivo (Regressão Linear):** Algoritmo matemático implementado manualmente (sem bibliotecas externas) para prever a geração de energia eólica futura com base na velocidade atual do vento e dados históricos.
3. **Lógica de Decisão Automatizada:** Aplicação de condicionais prioritárias e combinadas que mitigam riscos operacionais (ex: desligamento de setores supérfluos se a bateria cair para níveis críticos).

## Exemplo de Entrada e Saída

### Entrada de dados no teste do sistema:
* Velocidade do Vento Atual: `11 m/s`
* Consumo Solicitado pela Colônia: `70 kW`
* Histórico de Vento/Energia nas estruturas: `Vento [8, 10, 12] -> Energia [20, 25, 30]`

### Saída gerada no console:
```text
============================================================
 INICIALIZANDO MONITORAMENTO INTELIGENTE DA COLÔNIA 
============================================================
Acessando hierarquia do sistema... Colônia: Colônia Aurora

[PREVISÃO]: Para vento de 11 m/s -> Geração Eólica Estimada: 27.5 kW
Geração Solar Atual: 45 kW
Geração Total Calculada (Solar + Eólica Prevista): 72.5 kW
Consumo Atual Solicitado: 70 kW
Nível Atual das Baterias: 40%

[DECISÕES AUTOMÁTICAS DO SISTEMA]:
 - ALERTA: Energia < 50% E consumo alto. Ativando MODO ECONOMIA.
 - SUGESTÃO: Geração (72.5kW) excede o consumo (70kW). Armazenar 2.5kW excedentes nas baterias.
============================================================