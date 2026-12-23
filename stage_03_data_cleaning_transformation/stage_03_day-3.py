
import pandas as pd

# Load Stage 02 unified dataset
unified_orders = pd.read_csv("output/unified_orders.csv")

# Identify duplicate order IDs
duplicate_orders = unified_orders[
    unified_orders.duplicated(subset=["order_id"], keep=False)
]

print("\nDuplicate Orders Based on Order ID:")
print(duplicate_orders)

print("\nTotal Duplicate Records:", len(duplicate_orders))


# Task 13: Standardize Mobile Numbers and Dates

customers = pd.read_csv("data/03_customer_master.csv")
mobile_orders = pd.read_csv("data/02_mobile_application_orders.csv")

# Standardize mobile numbers
def standardize_mobile(mobile):
    if pd.isna(mobile):
        return None

    mobile = str(mobile)
    mobile = ''.join(char for char in mobile if char.isdigit())

    if mobile.startswith("91") and len(mobile) == 12:
        mobile = mobile[2:]

    if mobile.startswith("0") and len(mobile) == 11:
        mobile = mobile[1:]

    return mobile


customers["mobile_number"] = customers["mobile_number"].apply(
    standardize_mobile
)

mobile_orders["customer_mobile"] = mobile_orders["customer_mobile"].apply(
    standardize_mobile
)

# Standardize date formats
customers["registration_date"] = pd.to_datetime(
    customers["registration_date"], errors="coerce"
).dt.strftime("%Y-%m-%d")

mobile_orders["purchase_date"] = pd.to_datetime(
    mobile_orders["purchase_date"], errors="coerce"
).dt.strftime("%Y-%m-%d")

unified_orders["order_date"] = pd.to_datetime(
    unified_orders["order_date"], errors="coerce"
).dt.strftime("%Y-%m-%d")

# Display standardized data
print("\nStandardized Customer Mobile Numbers:")
print(customers[["customer_id", "mobile_number"]].head())

print("\nStandardized Mobile Order Numbers:")
print(mobile_orders[["mobile_order_id", "customer_mobile"]].head())

print("\nStandardized Order Dates:")
print(unified_orders[["order_id", "order_date"]].head())

# Task 14: Standardize Numeric Price and Quantity

unified_orders["unit_price"] = pd.to_numeric(
    unified_orders["unit_price"], errors="coerce"
)

unified_orders["quantity"] = pd.to_numeric(
    unified_orders["quantity"], errors="coerce"
)

print("\nStandardized Price and Quantity:")
print(unified_orders[["order_id", "unit_price", "quantity"]].head())

print("\nPrice Data Type:", unified_orders["unit_price"].dtype)
print("Quantity Data Type:", unified_orders["quantity"].dtype)

# Task 15: Handle Missing Customer and Invalid Product References

# Check missing customer references
missing_customers = unified_orders[
    unified_orders["customer_id"].isnull()
]

print("\nMissing Customer References:")
print(missing_customers[["order_id", "customer_id"]])
print("Total Missing Customer References:", len(missing_customers))


# Check invalid product references
products = pd.read_csv("data/04_product_master.csv")

valid_product_ids = products["product_id"].astype(str).tolist()

invalid_products = unified_orders[
    ~unified_orders["product_ref"].astype(str).isin(valid_product_ids)
]

print("\nInvalid Product References:")
print(invalid_products[["order_id", "product_ref"]])
print("Total Invalid Product References:", len(invalid_products))


# Task 16: Validate Payment Amounts Against Order Amounts

payments = pd.read_csv("data/05_payment_transactions.csv")

# Calculate order amount
unified_orders["order_amount"] = (
    unified_orders["unit_price"] * unified_orders["quantity"]
)

# Standardize payment amount
payments["payment_amount"] = pd.to_numeric(
    payments["payment_amount"], errors="coerce"
)

# Merge orders with payments
payment_validation = unified_orders.merge(
    payments,
    left_on="order_id",
    right_on="order_reference",
    how="left"
)

# Compare payment and order amounts
payment_validation["amount_match"] = (
    payment_validation["order_amount"]
    == payment_validation["payment_amount"]
)

print("\nPayment Amount Validation:")
print(
    payment_validation[
        ["order_id", "order_amount", "payment_amount", "amount_match"]
    ].head(10)
)

print("\nMatching Payment Amounts:",
      payment_validation["amount_match"].sum())

print("Mismatched Payment Amounts:",
      (~payment_validation["amount_match"]).sum())


# Task 17: Identify Missing Payment and Delivery Information

deliveries = pd.read_csv("data/06_delivery_information.csv")

# Find orders without payment information
paid_order_ids = payments["order_reference"].dropna().unique()

missing_payments = unified_orders[
    ~unified_orders["order_id"].isin(paid_order_ids)
]

# Find orders without delivery information
delivery_order_ids = deliveries["order_reference"].dropna().unique()

missing_deliveries = unified_orders[
    ~unified_orders["order_id"].isin(delivery_order_ids)
]

print("\nOrders with Missing Payment Information:")
print(missing_payments[["order_id", "source_system"]])
print("Total Missing Payment Records:", len(missing_payments))

print("\nOrders with Missing Delivery Information:")
print(missing_deliveries[["order_id", "source_system"]])
print("Total Missing Delivery Records:", len(missing_deliveries))


# Task 18: Prepare Data Quality Summary

# Count payment amount mismatches
mismatched_payments = payment_validation[
    payment_validation["payment_amount"].notna()
    & (~payment_validation["amount_match"])
]

# Create data quality summary
quality_summary = pd.DataFrame({
    "Data Quality Check": [
        "Total Orders",
        "Duplicate Records",
        "Missing Customer References",
        "Invalid Product References",
        "Mismatched Payment Amounts",
        "Missing Payment Records",
        "Missing Delivery Records"
    ],
    "Total Issues": [
        len(unified_orders),
        len(duplicate_orders),
        len(missing_customers),
        len(invalid_products),
        len(mismatched_payments),
        len(missing_payments),
        len(missing_deliveries)
    ]
})

print("\n========== DATA QUALITY SUMMARY ==========")
print(quality_summary.to_string(index=False))

# Save summary
import os
os.makedirs("output", exist_ok=True)

quality_summary.to_csv(
    "output/data_quality_summary.csv",
    index=False
)

print("\nData Quality Summary saved successfully!")