def calcular_urbi_score(zona):
    # Cálculo base del URBI Score (ajústalo a gusto)
    urbi_score = round((zona.plusvalia * 0.5 + zona.servicios * 0.3 - zona.inseguridad * 0.2), 2)
    roi = round(urbi_score * 1.4, 2)
    credito_sugerido = f"${round(roi * 250000, 2)} MXN"

    return {
        "zona": zona.nombre,
        "urbi_score": urbi_score,
        "roi": roi,
        "credito_sugerido": credito_sugerido
    }
