class DataProcessor:
    """
    Transforms structured tabular data into AI-ready text format.
    """

    def __init__(self, dataframe):
        self.df = dataframe
        self.processed_data = []

    def transform_to_text(self):
        """
        Converts each row into a structured text format.
        """
        for _, row in self.df.iterrows():
            row_text = " | ".join(
                [f"{col}: {val}" for col, val in row.items()]
            )
            self.processed_data.append(row_text)

        print(f"[INFO] Converted {len(self.processed_data)} rows into text format")
        return self.processed_data

    def get_processed_data(self):
        return self.processed_data
    
from chunker import DataChunker

if __name__ == "__main__":
    from data_loader import DataLoader

    loader = DataLoader("data/test.xlsx")
    df = loader.load_file()
    df = loader.clean_data()

    processor = DataProcessor(df)
    processed = processor.transform_to_text()

    chunker = DataChunker(processed, chunk_size=50)
    chunks = chunker.create_chunks()

    print(chunks[0])