import pandas as pd
from sklearn.ensemble import RandomForestRegressor


def train_rent_model():
    data = pd.DataFrame({
        "city": [
            "Indore", "Indore", "Bhopal", "Bhopal",
            "Mumbai", "Mumbai", "Pune", "Pune",
            "Delhi", "Delhi", "Bengaluru", "Hyderabad",
            "Jaipur", "Indore", "Pune", "Bhopal"
        ],
        "area": [
            800, 1200, 900, 1500, 800, 1800, 1000, 1500,
            1000, 1800, 1200, 1000, 800, 1800, 1100, 1600
        ],
        "bhk": [
            2, 3, 2, 3, 2, 4, 2, 3,
            2, 4, 2, 2, 2, 4, 2, 3
        ],
        "bathrooms": [
            2, 2, 2, 3, 2, 3, 2, 3,
            2, 3, 2, 2, 1, 3, 2, 3
        ],
        "furnishing": [
            "Furnished", "Semi-Furnished", "Furnished",
            "Semi-Furnished", "Furnished", "Semi-Furnished",
            "Furnished", "Furnished", "Furnished",
            "Semi-Furnished", "Furnished", "Semi-Furnished",
            "Unfurnished", "Furnished", "Furnished", "Furnished"
        ],
        "rent": [
            12000, 18000, 11000, 20000, 30000, 55000,
            18000, 25000, 25000, 50000, 26000, 17000,
            8000, 24000, 22000, 20000
        ]
    })

    encoded = pd.get_dummies(data, columns=["city", "furnishing"])
    X = encoded.drop("rent", axis=1)
    y = encoded["rent"]

    model = RandomForestRegressor(
        n_estimators=150,
        random_state=42
    )
    model.fit(X, y)
    return model, list(X.columns)


def predict_monthly_rent(model, feature_columns, city, area, bhk, bathrooms, furnishing):
    row = pd.DataFrame([{
        "area": area,
        "bhk": bhk,
        "bathrooms": bathrooms,
        "city": city,
        "furnishing": furnishing
    }])

    row = pd.get_dummies(row, columns=["city", "furnishing"])
    row = row.reindex(columns=feature_columns, fill_value=0)
    return round(float(model.predict(row)[0]))
