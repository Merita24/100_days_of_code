import csv

def extract_data(file_path):
    with open(file_path,"r",newline="",encoding="utf-8")as file:
        reader=csv.DictReader(file)

        records=list(reader)

        return records


def clean_data(records):
    cleaned_records=[]
    
    for record in records:
        try:
            product=record["product"].strip()
            quantity=int(record["quantity"].strip())
            price=float(record["unit_price"].strip())
            if not product:
                raise ValueError("Product name cannot be empty.")
            if quantity<=0 or price<=0:
                raise ValueError("Quantity and price must be non-negative.")
            cleaned_record={"product":product,"quantity":quantity,"price":price}
            cleaned_records.append(cleaned_record)
        except (ValueError, KeyError):
            continue
    return cleaned_records

def process_data(cleaned_records):
    processed_records=[]
    for record in cleaned_records:
        total_sales=record["quantity"]*record["price"]
        processed_record={"product":record["product"],"quantity":record["quantity"],"price":record["price"],"total_sales":total_sales}
        processed_records.append(processed_record)
    return processed_records


def export_data(processed_records):
    with open("data/processed_sales.csv","w", newline="", encoding="utf-8") as file:
        writer=csv.DictWriter(file, fieldnames=["product","quantity","price","total_sales"])
        writer.writeheader()
        writer.writerows(processed_records)

def export_summary(processed_records):
    total_sales=0
    for record in processed_records:
        total_sales+=record["total_sales"]
    with open("data/sales_summary.csv","w",newline="",encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["description", "total_sales"]
        )

        writer.writeheader()

        writer.writerow({
            "description": "Overall Sales",
            "total_sales": total_sales
        })
