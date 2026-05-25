from movies import movies

print("🎬 AI Movie Recommendation System")
print()

user_input = input(
    "Enter your favorite genres separated by comma: "
)

user_preferences = [
    genre.strip().lower()
    for genre in user_input.split(",")
]

recommendations = []

for movie in movies:
    score = 0

    for genre in movie["genres"]:
        if genre in user_preferences:
            score += 1

    if score > 0:
        recommendations.append((movie["name"], score))

recommendations.sort(key=lambda x: x[1], reverse=True)

print("\nRecommended Movies:\n")

for movie, score in recommendations:
    print(f"{movie} (match score: {score})")