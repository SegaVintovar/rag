import bm25s
from .pathes import PROJECT_DIR
from .datamodels.datamodels import (MinimalSource,
                                    UnansweredQuestion,
                                    StudentSearchResults,
                                    MinimalSearchResults,
                                    RagDataset,
                                    AnsweredQuestion)
from .tokenizer import tokenization_fn
import json


class Retriever():
    def __init__(self) -> None:
        sources = PROJECT_DIR / "data" / "processed" / "chunks_indexes.json"
        bm25_index = PROJECT_DIR / "data" / "processed" / "bm25_index"
        processed_dir = PROJECT_DIR / "data" / "processed"
        if not sources.exists() or not bm25_index.exists():
            raise Exception(
                f"No index found in {str(processed_dir)}."
                "Run the index command first."
                )
        try:
            self.retriever: bm25s.BM25 = bm25s.BM25.load(bm25_index)
        except Exception as e:
            e.add_note("Could not load bm25 index")
            raise e
        try:
            with open(sources, "r") as f:
                s_data = json.load(f)
        except Exception as e:
            e.add_note(
                f"Could not open and load chunk indexes data: {sources}")
            raise e
        # do i need this?
        self.source_data = s_data
        self.sources: list[MinimalSource] = [
            MinimalSource(**data) for data in s_data
            ]

    def search(
            self,
            question: UnansweredQuestion | AnsweredQuestion,
            top_k: int
            ) -> MinimalSearchResults:
        tkns = tokenization_fn(question.question)
        result = self.retriever.retrieve(query_tokens=tkns, k=top_k)
        search_results = []
        for position, score in zip(result.documents[0], result.scores[0]):
            source = self.sources[position]
            search_results.append(source)
            # print(f"Score: {score};\n{str(source)}")
        return MinimalSearchResults(
            question_id=question.question_id,
            question=question.question,
            retrieved_sources=search_results
            )
        # save search results?

    def search_batch(
            self,
            batch: RagDataset,
            top_k: int
            ) -> StudentSearchResults:
        search_results = []
        for query in batch.rag_questions:
            search_results.append(self.search(query, top_k))
        return StudentSearchResults(search_results=search_results, k=top_k)
