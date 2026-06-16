def make_decision(soil_moisture: int, rain_probability: int, pest_risk_high: bool) -> str:
    if pest_risk_high:
        return "Action Selected: Spray pesticide on crops immediately."
        
    elif rain_probability > 70:
        return "Action Selected: Pause irrigation. Rain is coming soon."
        
    elif soil_moisture < 40:
        return "Action Selected: Turn on water pumps to irrigate dry fields."
        
    return "Action Selected: Farm is completely stable. Keep monitoring."