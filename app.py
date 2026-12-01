from flask import Flask, request, render_template_string
from data import PROPERTIES
from model import train_rent_model, predict_monthly_rent

app = Flask(__name__)
model, feature_columns = train_rent_model()

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Haven | Real Estate Rental Marketplace</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    background: #f5f6f2;
    color: #26372f;
}

header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 22px 8%;
    background: white;
    position: sticky;
    top: 0;
    z-index: 10;
}

.logo {
    font-size: 28px;
    font-weight: bold;
    color: #315b49;
}

.logo span {
    color: orange;
}

nav a {
    text-decoration: none;
    margin-left: 25px;
    color: #333;
    font-weight: bold;
}

nav a:hover {
    color: #47775c;
}

.hero {
    min-height: 480px;
    padding: 100px 8%;
    display: flex;
    align-items: center;
    background:
    linear-gradient(90deg, #172c25 10%, transparent 100%),
    url("https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?w=1600")
    center/cover;
    color: white;
}

.hero h1 {
    font-size: 55px;
    margin-bottom: 20px;
}

.hero p {
    font-size: 18px;
    margin-bottom: 30px;
}

.btn {
    display: inline-block;
    background: #315b49;
    color: white;
    padding: 14px 25px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    text-decoration: none;
}

.btn:hover {
    background: #203e31;
}

.container {
    padding: 60px 8%;
}

.container h1,
.container h2 {
    margin-bottom: 30px;
}

.cards {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 25px;
}

.card {
    background: white;
    border-radius: 10px;
    overflow: hidden;
    padding-bottom: 20px;
    box-shadow: 0 5px 15px #00000012;
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-7px);
}

.card img {
    width: 100%;
    height: 210px;
    object-fit: cover;
}

.card h3,
.card p {
    margin: 15px;
}

.card h3 {
    color: #315b49;
}

.search-box {
    display: flex;
    gap: 10px;
    margin-bottom: 30px;
}

.search-box input {
    padding: 13px;
    border: 1px solid #ddd;
    border-radius: 5px;
    width: 250px;
}

.prediction {
    text-align: center;
    padding: 65px 20px;
    background: #e5ecdf;
}

.prediction h2 {
    margin-bottom: 15px;
}

.prediction p {
    margin-bottom: 25px;
}

.prediction-form {
    max-width: 550px;
    margin: 40px auto;
    background: white;
    padding: 35px;
    border-radius: 10px;
    box-shadow: 0 5px 20px #00000012;
}

.prediction-form h2 {
    text-align: center;
    margin-bottom: 25px;
}

.prediction-form label {
    display: block;
    margin: 15px 0 7px;
}

.prediction-form input,
.prediction-form select {
    width: 100%;
    padding: 12px;
    border: 1px solid #ccc;
    border-radius: 5px;
}

.prediction-form button {
    width: 100%;
    margin-top: 25px;
}

.result {
    margin-top: 25px;
    text-align: center;
    color: #315b49;
}

footer {
    text-align: center;
    background: #203b30;
    color: white;
    padding: 25px;
}

@media(max-width: 768px) {
    header {
        flex-direction: column;
        gap: 18px;
    }

    nav a {
        margin: 7px;
        font-size: 13px;
    }

    .hero h1 {
        font-size: 38px;
    }

    .cards {
        grid-template-columns: 1fr;
    }

    .search-box {
        flex-direction: column;
    }

    .search-box input {
        width: 100%;
    }

    .prediction-form {
        margin: 30px 15px;
    }
}
</style>
</head>
<body>

<header>
    <div class="logo">HAVEN<span>.</span></div>
    <nav>
        <a href="/">Home</a>
        <a href="/properties">Properties</a>
        <a href="/predict">AI Prediction</a>
    </nav>
</header>

{% if page == 'home' %}
<section class="hero">
    <div>
        <h1>Find Your Perfect<br>Rental Home</h1>
        <p>Discover beautiful homes at affordable prices.</p>
        <a href="/properties" class="btn">Explore Properties</a>
    </div>
</section>

<section class="container">
    <h2>Featured Properties</h2>
    <div class="cards">
        {% for p in properties[:3] %}
        <div class="card">
            <img src="{{p.image}}" alt="Property">
            <h3>{{p.name}}</h3>
            <p>{{p.city}} | {{p.bhk}} BHK</p>
            <h3>₹{{p.rent}} / Month</h3>
        </div>
        {% endfor %}
    </div>
</section>

<section class="prediction">
    <h2>AI Based Rent Prediction</h2>
    <p>Predict monthly property rent using Machine Learning.</p>
    <a href="/predict" class="btn">Predict Rent</a>
</section>

{% elif page == 'properties' %}
<section class="container">
    <h1>Available Rental Properties</h1>
    <form action="/properties" method="GET" class="search-box">
        <input type="text" name="city" placeholder="Enter City" value="{{city_query}}">
        <button class="btn">Search</button>
    </form>
    <div class="cards">
        {% for p in properties %}
        <div class="card">
            <img src="{{p.image}}" alt="Property">
            <h3>{{p.name}}</h3>
            <p>City: {{p.city}}</p>
            <p>{{p.bhk}} BHK</p>
            <p>{{p.area}} Sq.ft.</p>
            <h3>₹{{p.rent}} / Month</h3>
        </div>
        {% else %}
        <h2>No Properties Found</h2>
        {% endfor %}
    </div>
</section>

{% elif page == 'predict' %}
<section class="container">
    <form method="POST" class="prediction-form">
        <h2>AI Rent Prediction</h2>

        <label>City</label>
        <select name="city" required>
            <option>Indore</option>
            <option>Bhopal</option>
            <option>Mumbai</option>
            <option>Pune</option>
            <option>Delhi</option>
            <option>Bengaluru</option>
            <option>Hyderabad</option>
            <option>Jaipur</option>
        </select>

        <label>Area (Square Feet)</label>
        <input type="number" name="area" min="200" required>

        <label>BHK</label>
        <select name="bhk">
            <option>1</option>
            <option>2</option>
            <option>3</option>
            <option>4</option>
        </select>

        <label>Bathrooms</label>
        <select name="bathrooms">
            <option>1</option>
            <option>2</option>
            <option>3</option>
            <option>4</option>
        </select>

        <label>Furnishing</label>
        <select name="furnishing">
            <option>Unfurnished</option>
            <option>Semi-Furnished</option>
            <option>Furnished</option>
        </select>

        <button class="btn">Predict Rent</button>

        {% if prediction is not none %}
        <div class="result">
            <h2>Estimated Monthly Rent</h2>
            <h1>₹{{prediction}}</h1>
        </div>
        {% endif %}
    </form>
</section>
{% endif %}

<footer>
    <p>© 2026 HAVEN Real Estate Rental Marketplace</p>
    <p>Find Your Perfect Home With Smart Technology</p>
</footer>

<script>
document.querySelectorAll("a").forEach(function(link) {
    link.addEventListener("click", function() {
        console.log("Navigating to: " + link.href);
    });
});
</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(
        HTML,
        page="home",
        properties=PROPERTIES
    )


@app.route("/properties")
def property_list():
    city = request.args.get("city", "").strip()
    city_lower = city.lower()

    result = [
        p for p in PROPERTIES
        if city_lower in p["city"].lower()
    ] if city_lower else PROPERTIES

    return render_template_string(
        HTML,
        page="properties",
        properties=result,
        city_query=city
    )


@app.route("/predict", methods=["GET", "POST"])
def predict():
    prediction = None

    if request.method == "POST":
        city = request.form["city"]
        area = int(request.form["area"])
        bhk = int(request.form["bhk"])
        bathrooms = int(request.form["bathrooms"])
        furnishing = request.form["furnishing"]

        prediction = predict_monthly_rent(
            model=model,
            feature_columns=feature_columns,
            city=city,
            area=area,
            bhk=bhk,
            bathrooms=bathrooms,
            furnishing=furnishing
        )

    return render_template_string(
        HTML,
        page="predict",
        prediction=prediction
    )


if __name__ == "__main__":
    print("Real Estate Rental Marketplace Started!")
    print("Open http://127.0.0.1:5000")
    app.run(debug=True)
