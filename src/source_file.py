from pydantic import BaseModel, model_validator
from .chunk import Chunk
from .datamodels.datamodels import MinimalSource, DataType
from langchain_text_splitters import (
    CharacterTextSplitter,
    RecursiveCharacterTextSplitter,
    TextSplitter,
    Language)
from pathlib import Path
from chardet import UniversalDetector
import Stemmer


class SourceFile(BaseModel):
    """
    Represents single file from our corpus folder
    Takes Path, encoding, DataType and after init
    it assignes correct TextSplitter,
    opens a file,
    and creates a list of Chunks
    """
    path: Path
    encoding: str
    dtype: DataType
    chunk_size: int 
    last_mod_t: int = -1
    # data: str = ""
    splitter: TextSplitter | None = None
    chunks: list[Chunk] = []
    model_config = {"arbitrary_types_allowed": True}

    @model_validator(mode="after")
    def chunk_it(self) -> None:
        if self.dtype == DataType.MD:
            self.splitter = CharacterTextSplitter(
                chunk_size=self.chunk_size, chunk_overlap=50, separator="\n"
            )
        elif self.dtype == DataType.PY:
            self.splitter = RecursiveCharacterTextSplitter.from_language(
                language=Language.PYTHON,
                chunk_size=self.chunk_size,
                chunk_overlap=50
            )
        # open file, read into the data
        try:
            with open(self.path, mode="r", encoding=self.encoding) as f:
                data = f.read()
                data_4_chunks = self.splitter.split_text(data)
        except Exception:
            raise ValueError(
                f"Could not open/read/split the file {self.path}")
        # split data into chunks
        # chars = len(self.data)
        start = 0
        finish = -1
        for data in data_4_chunks:
            if len(data) > self.chunk_size:
                print(data)
            finish = len(data) + start
            self.chunks.append(
                Chunk(file_path=self.path,
                      first_character_index=start,
                      last_character_index=finish,
                      data_str=data
                      )
            )
            start = finish + 1
        return self

    def index_chunks(self, stemmer: Stemmer)

    # @staticmethod
    # def _detect_encoding(file_path: Path):
    #     with open(file_path, mode='rb') as file:
    #         detector = UniversalDetector()
    #         for line in file:
    #             detector.feed(line)
    #             if detector.done:
    #                 break
    #         detector.close()
    #     return detector.result['encoding']
