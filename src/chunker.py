class DataChunker:

    def __init__(self, data, chunk_size=120):
        self.data = data
        self.chunk_size = chunk_size
        self.chunks = []

    def create_chunks(self):

        for i in range(0, len(self.data), self.chunk_size):
            self.chunks.append(self.data[i:i + self.chunk_size])

        print(f"[INFO] Created {len(self.chunks)} chunks")
        return self.chunks