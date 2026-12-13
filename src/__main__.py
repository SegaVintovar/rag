"""Command-line entry point: uv run python -m src <command> [options]"""

import sys
from .indexer import Indexer
import fire

# Defaults only; every path can be overridden from the command line
DEFAULT_MAX_CHUNK_SIZE = 2000
DEFAULT_K = 10
RAW_DIR = "data/raw"
PROCESSED_DIR = "data/processed"


class RagCli():
    """Each public method of this class becomes a CLI command."""

    def index(self, max_chunk_size: int = DEFAULT_MAX_CHUNK_SIZE,
              raw_dir: str = RAW_DIR,
              processed_dir: str = PROCESSED_DIR) -> None:
        """Ingest raw_dir and build the index under processed_dir."""
        if not 1 <= max_chunk_size <= 2000:
            raise ValueError("max_chunk_size must be between 1 and 2000")
        # TODO: walk raw_dir, chunk every file, build and save the index
        indexer = Indexer(max_chunk_size, RAW_DIR)
        indexer.build()
        print(f"Ingestion complete! Indices saved under {processed_dir}/")


def main() -> None:
    try:
        fire.Fire(RagCli)
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()