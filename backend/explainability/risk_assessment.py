def evaluate_environmental_risks(N, P, K, temperature, humidity, ph, rainfall):
    """
    Evaluates the input parameters and returns a list of risk alerts.
    Each alert is a dictionary containing 'type' (danger, warning), 'title', and 'message'.
    """
    alerts = []

    # 1. Soil pH Risks
    if ph < 5.0:
        alerts.append({
            'type': 'danger',
            'title': 'Severe Soil Acidity',
            'message': f'Your pH is {ph}. This is highly acidic, which poses a severe risk of Aluminum toxicity and stunts root growth. Extensive liming is required immediately.'
        })
    elif ph > 8.5:
        alerts.append({
            'type': 'danger',
            'title': 'Severe Soil Alkalinity',
            'message': f'Your pH is {ph}. Soils this alkaline lock out essential micronutrients like Iron and Zinc (chlorosis). Consider adding organic matter and elemental sulfur.'
        })

    # 2. Temperature Risks
    if temperature > 40.0:
        alerts.append({
            'type': 'danger',
            'title': 'Heat Stress Imminent',
            'message': f'With temperatures reaching {temperature}°C, crops face a high risk of pollen sterilization and rapid wilting. Overhead irrigation or heat-resistant varieties are critical.'
        })
    elif temperature < 10.0:
        alerts.append({
            'type': 'warning',
            'title': 'Cold / Frost Risk',
            'message': f'Temperatures of {temperature}°C halt vegetative growth for most tropical/subtropical crops. Prepare frost protection measures.'
        })

    # 3. Rainfall / Moisture Risks
    if rainfall < 40.0:
        alerts.append({
            'type': 'warning',
            'title': 'Drought Conditions',
            'message': f'Rainfall is extremely low ({rainfall}mm). Unless you have a robust artificial irrigation (drip/sprinkler) setup, strictly stick to hard-drought resilient crops like Mothbeans or Lentils.'
        })
    elif rainfall > 300.0:
        alerts.append({
            'type': 'warning',
            'title': 'Water-logging / Fungal Risk',
            'message': f'Excessive rainfall ({rainfall}mm) causes root suffocation (hypoxia) and rampant fungal diseases. Ensure your field has deep drainage trenches.'
        })

    # 4. Nutrient Deficiencies (Basic Checks)
    if N < 20 and P < 20 and K < 20:
        alerts.append({
            'type': 'danger',
            'title': 'Extreme Nutrient Depletion',
            'message': 'Your NPK levels are dangerously low across the board. The land is essentially baron. Massive basal doses of complete fertilizers are required before planting anything.'
        })

    return alerts
