def recommend_activity(temp, condition):

    if temp >= 38:
        return [
            "Dubai Mall",
            "Museum of the Future",
            "Indoor Cafes",
            "Aquarium Visit"
        ]

    elif temp >= 28:
        return [
            "Beach Walk",
            "Dubai Marina",
            "Evening Desert Safari"
        ]

    else:
        return [
            "Outdoor Parks",
            "Walking Tours",
            "Global Village"
        ]