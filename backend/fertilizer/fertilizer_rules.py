def get_fertilizer(N, P, K):
    recommendations = []

    if N < 50:
        recommendations.append("Urea (Boost Nitrogen for leaf growth)")

    if P < 50:
        recommendations.append("DAP (Improve root development)")

    if K < 50:
        recommendations.append("MOP (Enhance overall plant strength)")

    if not recommendations:
        recommendations.append("Soil nutrients are balanced. Maintain current practices.")

    return recommendations