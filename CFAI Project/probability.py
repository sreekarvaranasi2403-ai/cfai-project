def calculate_bayes_pest_risk(prior_risk: float, true_positive: float, false_positive: float) -> float:
    total_chance = (true_positive * prior_risk) + (false_positive * (1.0 - prior_risk))
    
    if total_chance == 0:
        return 0.0
        
    return round((true_positive * prior_risk) / total_chance, 4)

def rain_prediction_probability(cloud_level: int) -> int:
    if cloud_level > 80:
        return 85
    elif cloud_level > 50:
        return 60
    return 25