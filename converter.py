import pandas as pd
import argparse
import logging
import os


# Configure logging
logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def csv_to_excel(input_file, output_file):
    try:
        # Check file existence
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"{input_file} not found!")

        # Read CSV
        df = pd.read_csv(input_file)

        # ----------------------
        # Data Cleaning
        # ----------------------

        # Fill missing values
        # df.fillna("N/A", inplace=True)
        # for col in df.columns:
        #    if df[col].dtype == "object":
        #       df[col] = df[col].fillna("N/A")
        #    else:
        #       df[col] = df[col].fillna(0)
        df = df.fillna("N/A")


        # Rename columns
        df.rename(columns={
            "Join_Date": "Joining Date"
        }, inplace=True)

        # Convert date column
        if "Joining Date" in df.columns:
            df["Joining Date"] = pd.to_datetime(
                df["Joining Date"],
                errors="coerce"
            )

        # Export to Excel
        # df.to_excel(output_file, index=False)
        with pd.ExcelWriter(output_file) as writer:
            df.to_excel(writer, sheet_name="Data", index=False)

            summary = pd.DataFrame({
            "Total Rows": [len(df)],
            "Total Columns": [len(df.columns)]
            })

            summary.to_excel(writer, sheet_name="Summary", index=False) 
        logging.info(
            f"Successfully converted {input_file} -> {output_file}"
        )

        print(f"Excel file saved as: {output_file}")

    except Exception as e:
        logging.error(str(e))
        print("Error:", e)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="CSV to Excel Converter"
    )

    parser.add_argument(
        "-i",
        "--input",
        required=True,
        help="Input CSV file"
    )

    parser.add_argument(
        "-o",
        "--output",
        required=True,
        help="Output Excel file"
    )

    args = parser.parse_args()

    csv_to_excel(args.input, args.output)