from services.data_processor import extract_data, clean_data, process_data, export_data, export_summary
file_path="data/raw_sales.csv"

sales_record=extract_data(file_path)

cleaned_records = clean_data(sales_record)

print(cleaned_records)
print("Valid records:", len(cleaned_records))

processed_records = process_data(cleaned_records)

for record in processed_records:
    print(record)

export_data(processed_records)
print("Processed data exported successfully!")

export_summary(processed_records)

print("ETL PIPELINE COMPLETED!")
print(f"Records extracted: {len(sales_record)}")
print(f"Valid records: {len(cleaned_records)}")
print(f"Records processed: {len(processed_records)}")