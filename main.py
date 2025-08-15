import pandas as pd
from datetime import datetime
from weather_utils import get_forecast_by_city, get_coords_by_city
import matplotlib.pyplot as plt
import os

def json_to_dataframe(forecast_json):
    rows = []
    for entry in forecast_json.get("list", []):
        dt_text = entry.get("dt_txt")  # Note: it's usually "dt_txt" not "dt_text"
        temps = entry.get("main", {})
        rows.append({
            "datetime": pd.to_datetime(dt_text),
            "temp_min": temps.get("temp_min"),  # Fixed: use temp_min consistently
            "temp_max": temps.get("temp_max"),
            "humidity": temps.get("humidity")
        })
    df = pd.DataFrame(rows)
    return df

def analyze_and_plot(df, city_name):
    df["date"] = df["datetime"].dt.date
    daily = df.groupby("date").agg(
        min_temp=("temp_min", "min"),  # Fixed: use temp_min column
        max_temp=("temp_max", "max"),
        mean_temp=("temp_min", "mean")  # Fixed: use temp_min for mean calculation
    ).reset_index()
    print("\nDaily Summary:\n", daily)

    hottest = daily.loc[daily["mean_temp"].idxmax()]
    coldest = daily.loc[daily["mean_temp"].idxmin()]

    print(f"\nHottest day: {hottest['date']} with mean temp {hottest['mean_temp']:.1f}°C")
    print(f"Coldest day: {coldest['date']} with mean temp {coldest['mean_temp']:.1f}°C")
    print(f"\nOverall average temperature for period: {daily['mean_temp'].mean():.1f}°C")

    csv_name = f"{city_name.lower().replace(' ', '_')}_forecast.csv"
    daily.to_csv(csv_name, index=False)
    print(f"\nSaved daily summary to {csv_name}")

    plt.figure(figsize=(8, 4))
    plt.plot(daily["date"], daily["mean_temp"], marker='o')
    plt.title(f"Mean daily temperature for {city_name}")
    plt.xlabel("Date")
    plt.ylabel("Mean Temperature (Celsius)")  # Fixed spelling
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def main():
    print("Weather Data Analyzer started...")  # Add this to confirm script runs
    
    city = input("Enter city name (e.g., Karachi, London): ")
    if not city:
        print("City required. Exiting.")
        return
    
    coords = get_coords_by_city(city)  # Fixed: changed coord to coords
    if coords:
        print(f"Resolved coordinates for {city}: lat={coords[0]}, lon={coords[1]}")
    else:
        print("Could not resolve coordinates. Proceeding with city name query.")
    
    try:
        forecast_json = get_forecast_by_city(city)
        if not forecast_json:
            print("No forecast data received.")
            return
            
        df = json_to_dataframe(forecast_json)
        if df.empty:
            print("No data returned.")
            return
            
        analyze_and_plot(df, city)
        
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()