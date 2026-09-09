```jsx
import React, { useState } from "react";

function App() {
  const [car, setCar] = useState({
    year: "",
    km: "",
    engine: "",
    mileage: "",
    fuel: "Petrol",
    transmission: "Manual"
  });

  const [price, setPrice] = useState(null);

  const handleChange = (e) => {
    setCar({
      ...car,
      [e.target.name]: e.target.value
    });
  };

  const predictPrice = (e) => {
    e.preventDefault();

    const year = Number(car.year);
    const km = Number(car.km);
    const engine = Number(car.engine);
    const mileage = Number(car.mileage);

    // Simple sample prediction formula
    // Replace this with your ML model/API later.
    let predictedPrice =
      (year - 2000) * 70000 +
      engine * 2500 +
      mileage * 10000 -
      km * 0.8;

    if (car.fuel === "Diesel") {
      predictedPrice += 50000;
    }

    if (car.transmission === "Automatic") {
      predictedPrice += 75000;
    }

    if (predictedPrice < 50000) {
      predictedPrice = 50000;
    }

    setPrice(Math.round(predictedPrice));
  };

  return (
    <div style={styles.page}>

      <div style={styles.container}>

        <h1 style={styles.title}>
          🚗 Car Price Prediction
        </h1>

        <p style={styles.subtitle}>
          Enter car details to predict its estimated price
        </p>

        <form onSubmit={predictPrice}>

          <label style={styles.label}>
            Manufacturing Year
          </label>

          <input
            type="number"
            name="year"
            value={car.year}
            onChange={handleChange}
            placeholder="Example: 2022"
            required
            style={styles.input}
          />

          <label style={styles.label}>
            Kilometers Driven
          </label>

          <input
            type="number"
            name="km"
            value={car.km}
            onChange={handleChange}
            placeholder="Example: 25000"
            required
            style={styles.input}
          />

          <label style={styles.label}>
            Engine Capacity (CC)
          </label>

          <input
            type="number"
            name="engine"
            value={car.engine}
            onChange={handleChange}
            placeholder="Example: 1500"
            required
            style={styles.input}
          />

          <label style={styles.label}>
            Mileage (KM/L)
          </label>

          <input
            type="number"
            name="mileage"
            value={car.mileage}
            onChange={handleChange}
            placeholder="Example: 18"
            required
            style={styles.input}
          />

          <label style={styles.label}>
            Fuel Type
          </label>

          <select
            name="fuel"
            value={car.fuel}
            onChange={handleChange}
            style={styles.input}
          >
            <option value="Petrol">Petrol</option>
            <option value="Diesel">Diesel</option>
            <option value="Electric">Electric</option>
          </select>

          <label style={styles.label}>
            Transmission
          </label>

          <select
            name="transmission"
            value={car.transmission}
            onChange={handleChange}
            style={styles.input}
          >
            <option value="Manual">Manual</option>
            <option value="Automatic">Automatic</option>
          </select>

          <button type="submit" style={styles.button}>
            Predict Price
          </button>

        </form>

        {price !== null && (
          <div style={styles.result}>

            <h2>Estimated Car Price</h2>

            <h1>
              ₹ {price.toLocaleString("en-IN")}
            </h1>

            <p>
              This is an estimated price based on the
              entered car information.
            </p>

          </div>
        )}

      </div>

    </div>
  );
}

const styles = {

  page: {
    minHeight: "100vh",
    backgroundColor: "#f1f5f9",
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    padding: "30px",
    fontFamily: "Arial, sans-serif"
  },

  container: {
    width: "450px",
    backgroundColor: "#ffffff",
    padding: "35px",
    borderRadius: "15px",
    boxShadow: "0 5px 20px rgba(0,0,0,0.15)"
  },

  title: {
    textAlign: "center",
    color: "#1e293b",
    marginBottom: "10px"
  },

  subtitle: {
    textAlign: "center",
    color: "#64748b",
    marginBottom: "25px"
  },

  label: {
    display: "block",
    fontWeight: "bold",
    marginTop: "15px",
    marginBottom: "7px",
    color: "#334155"
  },

  input: {
    width: "100%",
    padding: "12px",
    border: "1px solid #cbd5e1",
    borderRadius: "7px",
    fontSize: "15px",
    boxSizing: "border-box"
  },

  button: {
    width: "100%",
    padding: "13px",
    marginTop: "25px",
    border: "none",
    borderRadius: "7px",
    backgroundColor: "#2563eb",
    color: "white",
    fontSize: "17px",
    fontWeight: "bold",
    cursor: "pointer"
  },

  result: {
    marginTop: "25px",
    padding: "20px",
    textAlign: "center",
    backgroundColor: "#eff6ff",
    borderRadius: "10px"
  }
};

export default App;
```
