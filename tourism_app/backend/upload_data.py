import pandas as pd
from .db_connect import get_db_connection

def upload_travel_data(csv_file):
    df = pd.read_csv(csv_file)
    df.columns = df.columns.str.strip()

    conn = get_db_connection()
    cursor = conn.cursor()

    for _, row in df.iterrows():
        # Handle 'Unknown' values for EstablishmentYear
        est_year = row['Establishment Year']
        if est_year == 'Unknown' or pd.isna(est_year):
            est_year = None
        else:
            est_year = str(est_year)

        cursor.execute("""
            INSERT INTO travel_data (
                Zone, State, City, Name, Type, EstablishmentYear, TimeToVisit,
                GoogleRating, EntranceFee, AirportRadius, WeeklyOff,
                Significance, DSLRAllowed, ReviewsLakhs, BestTime
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            row['Zone'],
            row['State'],
            row['City'],
            row['Name'],
            row['Type'],
            est_year,
            row['time needed to visit in hrs'],
            row['Google review rating'],
            row['Entrance Fee in INR'],
            row['Airport with 50km Radius'],
            row['Weekly Off'],
            row['Significance'],
            row['DSLR Allowed'],
            row['Number of google review in lakhs'],
            row['Best Time to visit']
        ))

    conn.commit()
    conn.close()
    print("✅ travel_data uploaded successfully!")

if __name__ == "__main__":
    upload_travel_data("travel_data.csv")
