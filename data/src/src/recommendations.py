def get_recommendation(category):

    recommendations = {
        "Certificate Delay":
            "Review pending certificate applications.",

        "Water Supply":
            "Inspect water supply infrastructure.",

        "Pension":
            "Review pending pension payments.",

        "Infrastructure":
            "Inspect affected public infrastructure."
    }

    return recommendations.get(
        category,
        "Departmental review is recommended."
    )
