# Estimated average Metric Tons (t) per Hectare for optimal conditions
CROP_BASE_YIELD_HA = {
    'apple': 30.0,
    'banana': 40.0,
    'blackgram': 1.5,
    'chickpea': 1.5,
    'coconut': 10.0,
    'coffee': 1.5,
    'cotton': 2.0,
    'grapes': 25.0,
    'jute': 3.0,
    'kidneybeans': 1.5,
    'lentil': 1.5,
    'maize': 6.0,
    'mango': 15.0,
    'mothbeans': 1.0,
    'mungbean': 1.5,
    'muskmelon': 25.0,
    'orange': 20.0,
    'papaya': 60.0,
    'pigeonpeas': 1.5,
    'pomegranate': 15.0,
    'rice': 5.0,
    'watermelon': 35.0
}

# Estimated average market price (INR) per Metric Ton (Approximate)
CROP_PRICE_PER_TON = {
    'apple': 75000,
    'banana': 25000,
    'blackgram': 66000,
    'chickpea': 74000,
    'coconut': 50000,
    'coffee': 250000,
    'cotton': 125000,
    'grapes': 100000,
    'jute': 41000,
    'kidneybeans': 91000,
    'lentil': 75000,
    'maize': 20000,
    'mango': 58000,
    'mothbeans': 50000,
    'mungbean': 66000,
    'muskmelon': 41000,
    'orange': 66000,
    'papaya': 33000,
    'pigeonpeas': 74000,
    'pomegranate': 83000,
    'rice': 29000,
    'watermelon': 25000
}

def calculate_yield_and_revenue(crop_name, farm_area_ha, ai_match_probability):
    """
    Calculates estimated yield and revenue.
    The AI match probability (which measures environmental suitability)
    acts as the Yield Efficiency factor. For example, if the soil is a 90%
    match to the crop's optimal conditions, the farmer harvests 90% of the maximum theoretical yield.
    """
    base_yield = CROP_BASE_YIELD_HA.get(crop_name, 10.0)
    base_price = CROP_PRICE_PER_TON.get(crop_name, 500)
    
    # Efficiency floor: even if suitability is low, some stubborn plants grow, 
    # but efficiency scales dynamically based on the ML probability score.
    efficiency = max(0.3, ai_match_probability)
    
    # Final tons = (Tons/Hectare) * Hectares * SuitabilityFactor
    estimated_tons = base_yield * farm_area_ha * efficiency
    
    # Final revenue = Tons * Value
    estimated_revenue = estimated_tons * base_price
    
    return {
        "efficiency_score": round(efficiency * 100, 1),
        "estimated_tons": round(estimated_tons, 2),
        "projected_revenue": int(estimated_revenue)
    }
