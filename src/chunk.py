from .datamodels.datamodels import MinimalSource
from pydantic import model_validator
from pathlib import Path
import bm25s
import Stemmer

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

    def index_me(self, stemmer: Stemmer) -> None:
        ...

    # def chunk_or_not_to_chunk(self) -> None:
    #     if len(self.data_str) > self.max_chunk_size:
    #         # chunk it
    #         # print(f"{self.file_path} has to be splitted")
    #         splits = self.splitter.split_text(self.data_str)
    #         for ch in splits:
    #             fci = self.data_str.index(ch)               #  first char ids
    #             lci = self.data_str.index(ch[-10:]) + 10     #  last char ids
    #             self.chunks.append(Chunk(
    #                 data_str=ch,
    #                 first_character_index=fci,
    #                 last_character_index=lci
    #             ))
    #     else:
    #         # print(f"{self.file_path} been added to the list of chunks")
    #         self.chunks.append(Chunk(
    #             data_str=self.data_str,
    #             first_character_index=0,
    #             last_character_index=len(self.data_str)
    #             ))
    #     return self

    def to_source(self) -> MinimalSource:
        return MinimalSource(
            self.file_path,
            self.first_character_index,
            self.last_character_index)
