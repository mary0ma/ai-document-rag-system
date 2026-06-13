import pandas as pd
from typing import Optional

class DataLoader:
    """
    Handles loading and basic preprocessing of structured files.
    Designed for integration with downstream AI pipeline.
    """

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.data: Optional[pd.DataFrame] = None

    def load_file(self) -> pd.DataFrame:
        """
        Loads Excel or CSV file into a DataFrame.
        """
        try:
            if self.file_path.endswith(".xlsx"):
                self.data = pd.read_excel(self.file_path)
            elif self.file_path.endswith(".csv"):
                self.data = pd.read_csv(self.file_path)
            else:
                raise ValueError("Unsupported file format")

            print(f"[INFO] File loaded successfully: {self.file_path}")
            return self.data

        except Exception as e:
            print(f"[ERROR] Failed to load file: {e}")
            raise

    def clean_data(self) -> pd.DataFrame:
        """
        Basic cleaning: remove nulls, trim column names.
        """
        if self.data is None:
            raise ValueError("No data loaded. Call load_file() first.")

        # Normalize column names
        self.data.columns = self.data.columns.str.strip().str.lower()

        # Drop empty rows
        self.data = self.data.dropna(how="all")

        print("[INFO] Data cleaned successfully")
        return self.data

    def get_data(self) -> pd.DataFrame:
        return self.data
    
if __name__ == "__main__":
    loader = DataLoader("data/test.xlsx")

    df = loader.load_file()
    df = loader.clean_data()

    print(df.head())