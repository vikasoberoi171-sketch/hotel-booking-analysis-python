"""
Hotel Booking & Revenue Analysis (Python EDA Project)
Author: Vikas Singh | Built during training at IICS Institute, New Delhi
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def main():
    sns.set_theme(style="whitegrid", palette="crest")
    df = pd.read_csv("hotel_bookings_raw.csv", parse_dates=["CHECK-IN DATE", "CHECK-OUT DATE"])

    # Clean text columns and compute derived metrics
    clean = df.copy()
    clean["CUSTOMER NAME"] = clean["CUSTOMER NAME"].str.strip().str.title()
    clean["ROOM TYPE"] = clean["ROOM TYPE"].str.strip().str.upper()
    clean["AMOUNT_MISSING"] = clean["AMOUNT"].isna()
    clean["RATE_PER_NIGHT"] = clean["AMOUNT"] / clean["TOTAL DAYS"]
    clean["CHECK-IN WEEK"] = clean["CHECK-IN DATE"].dt.to_period("W").dt.start_time
    clean["REPEAT_GUEST"] = clean.duplicated("CUSTOMER NAME", keep=False)
    clean.to_csv("hotel_bookings_clean.csv", index=False)

    billed = clean[~clean["AMOUNT_MISSING"]]
    print("=== KPI SUMMARY ===")
    print(f"Total bookings           : {len(clean)}")
    print(f"Billed bookings          : {len(billed)} (Missing amount: {clean['AMOUNT_MISSING'].sum()})")
    print(f"Total billed revenue     : Rs {billed['AMOUNT'].sum():,.0f}")
    print(f"Average length of stay   : {clean['TOTAL DAYS'].mean():.1f} nights")
    print(f"Revenue per room-night   : Rs {billed['AMOUNT'].sum() / billed['TOTAL DAYS'].sum():,.0f}")

    room = billed.groupby("ROOM TYPE").agg(
        bookings=("BOOKING_ID", "count"),
        revenue=("AMOUNT", "sum"),
        nights=("TOTAL DAYS", "sum"),
        avg_stay=("TOTAL DAYS", "mean"),
    )
    room["revenue_share_%"] = room["revenue"] / room["revenue"].sum() * 100
    room["revenue_per_night"] = room["revenue"] / room["nights"]
    print("\n=== ROOM TYPE PERFORMANCE ===")
    print(room.round(2))


if __name__ == "__main__":
    main()
