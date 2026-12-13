"""Command-line entry point: uv run python -m src <command> [options]"""

import sys
from .indexer import Indexer
import fire
from .pathes import PROJECT_DIR, DATA_DIR

# Defaults only; every path can be overridden from the command line
DEFAULT_MAX_CHUNK_SIZE = 2000
DEFAULT_K = 10
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"


class RagCli():
    """Each public method of this class becomes a CLI command."""

    def index(self, max_chunk_size: int = DEFAULT_MAX_CHUNK_SIZE,
              raw_dir: str = RAW_DIR,
              processed_dir: str = PROCESSED_DIR) -> None:
        """Ingest raw_dir and build the index under processed_dir."""
        if not 1 <= max_chunk_size <= 2000:
            raise ValueError("max_chunk_size must be between 1 and 2000")
        # TODO: walk raw_dir, chunk every file, build and save the index
        indexer = Indexer(max_chunk_size, raw_dir, processed_dir)
        indexer.build()
        print(f"Ingestion complete! Indices saved under {processed_dir}/")

    def search(self, query: str, top_k: int):
        ...

    def search_dataset(self, dataset_path, top_k, save_directory):
        ...

    def answer(self, student_search_results_path, save_directory):
        ...

    def evaluate(self, student_search_results_path, dataset_path):
        ...


def main() -> None:
    fire.Fire(RagCli)
    # try:
    #     fire.Fire(RagCli)
    # except Exception as e:
    #     print(f"Error: {str(e)}", file=sys.stderr)
    #     sys.exit(1)


if __name__ == "__main__":
    main()
