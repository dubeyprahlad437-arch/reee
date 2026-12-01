# HAVEN — Real Estate Rental Marketplace & AI Rent Predictor

A Flask web application that showcases rental properties with city search and estimates monthly rent using a `RandomForestRegressor` machine learning model.

## Features

- **Home Page (`/`)**: Hero banner, featured rental properties, and AI rent prediction callout.
- **Properties Directory (`/properties`)**: Browse rental listings and filter by city name.
- **AI Rent Prediction (`/predict`)**: Estimate monthly rent based on city, area (sq. ft.), BHK, bathrooms, and furnishing status.

## Project Structure

```text
haven-real-estate-rental-marketplace/
├── app.py              # Flask application, routes, and HTML/CSS/JS UI
├── data.py             # Sample property listings dataset
├── model.py            # RandomForestRegressor training and rent prediction logic
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Setup & Run Locally

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the Flask server**
   ```bash
   python app.py
   ```

3. Open `http://127.0.0.1:5000` in your browser.
