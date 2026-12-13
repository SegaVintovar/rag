from pathlib import Path
from tqdm import tqdm


class Indexer():
    def __init__(self, max_chunk_size: int,
                 raw_dir: str,
                 processed_dir: str) -> None:
        self.max_chunk_size = max_chunk_size
        self.raw_dir: Path = Path(raw_dir)
        self.processed_dir: Path = Path(processed_dir)

    def build(self) -> None:
