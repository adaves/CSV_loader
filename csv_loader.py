import pandas as pd

def load_csv_file(filepath: str) -> pd.DataFrame:
    """
    Load sales CSV with comprehensive error handling.

    Args:
        filepath: Path to CSV file

    Returns:
        pd.DataFrame with sales data

    Raises:
        FileNotFoundError: If files does not exist
        ValueError: If file is not a CSV or is empty
    """
    try:
        # Load CSV file
        with open(filepath, 'r') as f:
            df = pd.read_csv(f)
            print("File read successfully.")
    
    except FileNotFoundError:
        print("File not found.")
        return None
    except PermissionError:
        print("Permission denied to read file.")
        return None
    except (pd.errors.ParserError, UnicodeDecodeError):
        print("Not a valid CSV/text file")
        return None
    except pd.errors.EmptyDataError:
        print("Input file is empty")
        return None 
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None
    else:
        print("Backup not needed")
    finally:
        print("Cleanup complete")

    return df

def main_loop():
    """
    The main script loop, all actions are taken here. 
    """
    filepath1 = "/Users/adamdaves/Documents/reference_docs/jan.9.2026/data/sim_sales_data_1.csv"
    wrongType_file = "/Users/adamdaves/Documents/reference_docs/jan.9.2026/data/sim_sales_data_9.rtf"
    empty_file = "/Users/adamdaves/Documents/reference_docs/jan.9.2026/data/sim_sales_data_8.csv"
    wrong_path = "/User/adamdaves/Documents/reference_docs/jan.9.2026/data/sim_sales_data_7.csv"
    df1 = load_csv_file(filepath1)
    df2 = load_csv_file(wrongType_file)
    df3 = load_csv_file(empty_file)
    df4 = load_csv_file(wrong_path)

    print(df1.head())

if __name__ == "__main__":

    main_loop()
