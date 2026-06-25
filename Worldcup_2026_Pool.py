## Fiffa Worldcup Pool * This is just a personal project not meat to gambling in any form or promote glambling an how**

# ⚽ FIFA WORLD CUP 2026 QUINIELA ⚽

print("=" * 50)
print("🏆 FIFA WORLD CUP 2026 QUINIELA 🏆")
print          ("Entry FEE $5")
print("=" * 50)



# Ask customer name
customer_name = input("\nEnter your name: ")

print(f"\nWelcome {customer_name}!")
print("Predict the outcome of each match.")
print("\n1 = Home Team Wins")
print("X = Draw/Tie")
print("2 = Away Team Wins")

# ===================================================
# ADD YOUR MATCHES HERE
# ===================================================

matches = [
    {
        "home": "🇲🇽 Mexico",
        "away": "🇿🇦 South Africa",
        "date": "June 11, 2026"
    },
    {
        "home": "🇰🇷 South Korea",
        "away": "🇨🇿 Czechia",
        "date": "June 11, 2026"
    },
    {
        "home": "🇨🇦 Canada",
        "away": "🇧🇦 Bosnia and Herzegovina",
        "date": "June 12, 2026"
    },
    {
        "home": "🇺🇸 United States",
        "away": "🇵🇾 Paraguay",
        "date": "June 12, 2026"
    },
    {
        "home": "🇧🇷 Brazil",
        "away": "🇲🇦 Morocco",
        "date": "June 13, 2026"
    },
    {
        "home": "🇩🇪 Germany",
        "away": "🇨🇼 Curaçao",
        "date": "June 14, 2026"
    },
    {
        "home": "🇳🇱 Netherlands",
        "away": "🇯🇵 Japan",
        "date": "June 14, 2026"
    },
    { "home": "🇦🇷 Argentina",
        "away": "🇪🇸 Spain",
        "date": "June 15, 2026"
        
        }
     
]

# ===================================================
# END OF MATCH SECTION
# ===================================================

predictions = {}

# Loop through matches


for match in matches:

    print("\n" + "=" * 50)
    print(f"📅 {match['date']}")
    print(f"⚽ {match['home']} vs {match['away']}")
    print("=" * 50)

    while True:

        prediction = input(
            "\nPrediction (1 = Home, X = Draw/Tie, 2 = Away): "
        ).upper()

        if prediction in ["1", "X", "2"]:

            match_name = (
                f"{match['home']} vs {match['away']}"
            )

            predictions[match_name] = prediction

            break

        print("❌ Invalid selection. Please enter 1, X, or 2.")
          
#================================================================
# DISPLAY CUSTOMER PICKS
# ===================================================

print("\n")
print("=" * 60)
print(f"🏆 {customer_name.upper()}'S QUINIELA PICKS")
print("=" * 60)

for match, prediction in predictions.items():

    if prediction == "1":
        result = "🏠 Home Team Wins"

    elif prediction == "2":
        result = "✈️ Away Team Wins"

    else:
        result = "🤝 Draw/Tie"

    print(f"\n{match}")
    print(f"Prediction: {result}")

print("\n" + "=" * 60)
print("✅ Predictions Saved Successfully!")
print("🍀 Good Luck!")
print("=" * 60)

  

