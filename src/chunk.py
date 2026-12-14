from .datamodels.datamodels import MinimalSource
from pydantic import model_validator
# from pathlib import Path
# import bm25s
# import Stemmer


class Chunk(MinimalSource):
    # path: Path
    # first_character_index: int
    # last_character_index: int
    data_str: str

    @model_validator(mode='after')
    def validator(self) -> None:
        if len(self.data_str) != (
         self.last_character_index - self.first_character_index):
            raise ValueError("Data doesn`t match first and last char indexes")
        # index it? lexical - BM25 or TF-IDF and semantical - Vector embedding
        # stemmer = Stemmer.Stemmer("english")
        return self

    def to_source(self) -> MinimalSource:
        return MinimalSource(
            file_path=self.file_path,
            first_character_index=self.first_character_index,
            last_character_index=self.last_character_index)
