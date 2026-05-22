def inicializar_colonia(): 
    colonia = {
        "nome": "Colônia Aurora",
        "status_general": "Operacional",
       
        "subsistemas": {
            "energetico": {
                "solar": {"geracao_atual": 45, "status": "ativo"},
                "eolico": {"geracao_atual": 35, "status": "ativo"},
                "reserva_baterias": 40
            },
            "suporte_vida": {
                "oxigenio": {"nivel": 98, "status": "Critico - Prioridade Maxima"},
                "agua": {"reserva_litros": 15000, "status": "Estável"},
            },
            "nao_essenciais": {
                "laboratorios": {"consumo_kw": 25, "status": "ativo"},
                "estufas_lazer": {"consumo_kw": 15, "status": "ativo"},
            }
        },
        "historico_previsao": {
            "velocidade_vento_m_s": [8, 10, 12],
            "energia_gerada_kw": [20, 25, 30]
        }
    }
    return colonia 


def prever_geracao_eolica(velocidade_vento, historico):
    X = historico["velocidade_vento_m_s"]  
    Y = historico["energia_gerada_kw"]
    n = len(X)

    media_X = sum(X) / n
    media_Y = sum(Y) / n

    numerador = sum((X[i] - media_X) * (Y[i] - media_Y) for i in range(n))
    denominador = sum((X[i] - media_X) ** 2 for i in range(n))
    
    b1 = numerador / denominador
    b0 = media_Y - (b1 * media_X)

    previsao = (b1 * velocidade_vento) + b0
    return round(previsao, 2)


def analisar_e_tomar_decisoes(energia_reserva, consumo_atual, geracao_total):
    """
    Avalia os parâmetros recebidos e aplica as regras lógicas de prioridade da colônia.
    """
    decisoes = []
    
   
    if energia_reserva < 20:
        decisoes.append("ALERTA CRÍTICO: Bateria abaixo de 20%! Desligando laboratórios e estufas.")
        decisoes.append("SISTEMA: Mantendo apenas o suporte à vida ligado.")
        return decisoes

   
    if energia_reserva < 50 and consumo_atual > 60:
        decisoes.append("ALERTA: Energia < 50% E consumo alto. Ativando Modo Economia.")
    elif energia_reserva < 50:
        decisoes.append("ALERTA: Energia abaixo de 50%. Reduzir consumo não essencial.")

    
    if consumo_atual > geracao_total:
        decisoes.append("ALERTA: Consumo maior que a geração atual. Risco de queda de energia.")
    elif geracao_total > consumo_atual:
        decisoes.append("SUGESTÃO: Geração maior que o consumo. Armazenar energia excedente nas baterias.")
        
    return decisoes


def executar_sistema_integrado(vento_atual, consumo_simulado):
    print("=" * 60)
    print(" INICIALIZANDO MONITORAMENTO INTELIGENTE DA COLÔNIA ")
    print("=" * 60)
    
    dados = inicializar_colonia()
    print(f"Acessando hierarquia do sistema... Colônia: {dados['nome']}")

    historico = dados["historico_previsao"]
    previsao_eolico = prever_geracao_eolica(vento_atual, historico)
    print(f"\n[PREVISÃO]: Para vento de {vento_atual} m/s -> Geração Eólica Estimada: {previsao_eolico} kW")

    dados["subsistemas"]["energetico"]["eolico"]["geracao_atual"] = previsao_eolico

    solar_atual = dados["subsistemas"]["energetico"]["solar"]["geracao_atual"]
    geracao_total = solar_atual + previsao_eolico
    reserva_atual = dados["subsistemas"]["energetico"]["reserva_baterias"]
    
    print(f"Geração Solar Atual: {solar_atual} kW")
    print(f"Geração Total Calculada (Solar + Eólica Prevista): {geracao_total} kW")
    print(f"Consumo Atual Solicitado: {consumo_simulado} kW")
    print(f"Nível Atual das Baterias: {reserva_atual}%")

    acoes = analisar_e_tomar_decisoes(reserva_atual, consumo_simulado, geracao_total)
    
    print("\n[DECISÕES AUTOMÁTICAS DO SISTEMA]:")
    for acao in acoes:
        print(f" - {acao}")
    print("=" * 60 + "\n")

if __name__ == "__main__":
    
    executar_sistema_integrado(vento_atual=11, consumo_simulado=70)

    executar_sistema_integrado(vento_atual=14, consumo_simulado=30)