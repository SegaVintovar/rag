"""Command-line entry point: uv run python -m src <command> [options]"""

import sys
from .indexer import Indexer
from .retriever import Retriever
import fire
from .pathes import PROJECT_DIR, DATA_DIR
from bm25s import Results
import os
import json
from .datamodels.datamodels import RagDataset, MinimalSearchResults, UnansweredQuestion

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
        # if not self.indexer:
        self.indexer = Indexer(max_chunk_size, raw_dir, processed_dir)
        self.indexer.build()
        print(f"Ingestion complete! Indices saved under {processed_dir}/")

    def search(
            self,
            query: str,
            k: int,
            # scores: bool = False
            ) -> None:
        # check if bm25 index is built
        if not os.path.exists(PROCESSED_DIR / "bm25_index"):
            print(
                "Error. No index found. Run index first,",
                "so you can do search within it")
        # query should become UnansweredQuestion
        retriever = Retriever()
        question = UnansweredQuestion(question=query)
        print(retriever.search(question, k))

    def search_dataset(
            self, dataset_path: str, top_k: int, save_directory: str
            ) -> None:
        # open dataset, upload questions
        # query -> unanswered question -> studentSearchResult
        # save search results
        # write a StudentSearchResults JSON file
        # check if bm25 index is built
        if not os.path.exists(PROCESSED_DIR / "bm25_index"):
            print(
                "Error. No index found. Run index first,",
                "so you can do search within it")
            sys.exit(1)

        def load_dataset(dataset_path: str) -> list[UnansweredQuestion]:
            dataset_full_path = PROJECT_DIR / dataset_path
            try:
                with open(dataset_full_path, mode="r") as f:
                    dataset = json.load(f)["rag_questions"]
            except Exception as e:
                raise e
            list_of_questions = []
            for entry in dataset:
                list_of_questions.append(UnansweredQuestion(**entry))
            return RagDataset(rag_questions=list_of_questions)

        try:
            rag_dataset = load_dataset(dataset_path)
        except Exception as e:
            e.add_note(f"Could not download dataset: {dataset_path}")
            raise e
        retriever = Retriever()
        results = retriever.search_batch(rag_dataset, top_k)
        save_location = PROJECT_DIR / save_directory / "JSONresults.json"
        try:
            with open(save_location, "w") as f:
                json.dump(results.model_dump_json(), f, indent=4)
        except Exception as e:
            e.add_note(
                f"Could not save student search results here: {str(
                    save_location)}"
                )
            raise e
        else:
            print(
                f"Student Search Results were successfully saved here: {str(
                    save_location)}"
                )

    def answer(self, student_search_results_path, save_directory):
        # based on search results
        # Generator
        # open search results, pass them into the generator
        # it should return 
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
