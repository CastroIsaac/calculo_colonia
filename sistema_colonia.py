def inicializar_colonia(): 
    colonia = {
        "nome": "Colônia Aurora",
        "status_geral": "Operacional",
        "susbsistemas": {
            "energetico": {
                "solar": {"geracao_atual": 45, "status": "ativo"},
                "eolico": {"geracao_atual": 35, "status": "ativo"},
                "reserva_baterias": 40
            },
            "suporte_vida": {
                "oxigenio": {"nivel": 98, "status": "Critico - Prioridade Maxima"},
                "agua": {"reserva_litros": 15000, "status": "Estável"},
            }
        }
    }