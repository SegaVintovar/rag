import bm25s
from .pathes import PROJECT_DIR
from .datamodels.datamodels import MinimalSource
from .tokenizer import tokenization_fn
import json


class Retriever():
    def __init__(self) -> None:
        sources = PROJECT_DIR / "data" / "processed"/ "chunks_indexes.json"
        bm25_index = PROJECT_DIR / "data" / "processed"/ "bm25_index"
        processed_dir = PROJECT_DIR / "data" / "processed"
        if not sources.exists() or not bm25_index.exists():
            raise Exception(
                f"No index found in {str(processed_dir)}. Run the index command first."
                )
        # try:
        self.retriever: bm25s.BM25 = bm25s.BM25.load(bm25_index)
        # except Exception as e:
        #     e.add_note("Could not load bm25 index")
        #     raise e
        with open(sources, "r") as f:
            s_data = json.load(f)
            # source_data = f.read()
        # print(source_data)
        self.source_data = s_data
        self.sources: list[MinimalSource] = [
            MinimalSource(**data) for data in s_data
            ]

    def search(self, query: str, top_k: int) -> None:
        tkns = tokenization_fn(query)
        result = self.retriever.retrieve(query_tokens=tkns, k=top_k)
        for position, score in zip(result.documents[0], result.scores[0]):
            source = self.sources[position]
            print(f"Score: {score};\n{str(source)}")
        # save search results?

    def search_batch(self, batch: list[str], top_k: int) -> None:
        for query in batch:
            self.search(query, top_k)