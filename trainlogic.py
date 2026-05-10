# Let's run it interactively! Open a Python shell:
# bash
# cd backend
# source .venv/bin/activate
# python3
# Then paste this in:
# python
import numpy as np
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LogisticRegression

# Fake small dataset - 4 matches, 3 teams
results_data = [
    {"home": "Chelsea",  "away": "Burnley", "home_goals": 2, "away_goals": 0},
    {"home": "Arsenal",  "away": "Chelsea", "home_goals": 0, "away_goals": 1},
    {"home": "Burnley",  "away": "Arsenal", "home_goals": 1, "away_goals": 1},
    {"home": "Chelsea",  "away": "Arsenal", "home_goals": 3, "away_goals": 1},
]

# Step 1 - extract names and goals
home_names = np.array([r["home"] for r in results_data])
away_names = np.array([r["away"] for r in results_data])
home_goals = np.array([r["home_goals"] for r in results_data])
away_goals = np.array([r["away_goals"] for r in results_data])

print("=== Step 1: Raw arrays ===")
print("home_names:", home_names)
print("away_names:", away_names)
print("home_goals:", home_goals)
print("away_goals:", away_goals)

# Step 2 - combine all team names
team_names = np.array(list(home_names) + list(away_names)).reshape(-1, 1)
print("\n=== Step 2: All team names combined ===")
print("team_names:\n", team_names)

# Step 3 - fit encoder
team_encoding = OneHotEncoder(sparse_output=False).fit(team_names)
print("\n=== Step 3: Encoder categories ===")
print("categories:", team_encoding.categories_)

# Step 4 - encode home and away
encoded_home = team_encoding.transform(home_names.reshape(-1, 1))
encoded_away = team_encoding.transform(away_names.reshape(-1, 1))
print("\n=== Step 4: Encoded home teams ===")
print(encoded_home)
print("\nEncoded away teams:")
print(encoded_away)

# Step 5 - concatenate
x = np.concatenate([encoded_home, encoded_away], 1)
print("\n=== Step 5: X matrix (home + away concatenated) ===")
print("Shape:", x.shape)
print(x)

# Step 6 - build y
y = np.sign(home_goals - away_goals)
print("\n=== Step 6: Y (outcomes) ===")
print(y)
print("(+1=home win, -1=away win, 0=draw)")

# Step 7 - train model
model = LogisticRegression(penalty="l2", fit_intercept=False, C=1)
model.fit(x, y)
print("\n=== Step 7: Model trained! ===")
print("Coefficients shape:", model.coef_.shape)

# Step 8 - predict
print("\n=== Step 8: Prediction ===")
print("Predicting Chelsea vs Burnley...")
enc_home = team_encoding.transform(np.array(["Chelsea"]).reshape(-1, 1))
enc_away = team_encoding.transform(np.array(["Burnley"]).reshape(-1, 1))
x_pred = np.concatenate([enc_home, enc_away], 1)
print("Prediction row shape:", x_pred.shape)
print("Prediction row:", x_pred)
pred = model.predict(x_pred)
print("Prediction:", pred)
print("Outcome:", "HOME" if pred > 0 else "AWAY" if pred < 0 else "DRAW")