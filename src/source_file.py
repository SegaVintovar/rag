from pydantic import BaseModel, model_validator
from .chunk import Chunk
from .datamodels.datamodels import DataType
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
    TextSplitter,
    Language)
from pathlib import Path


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
    # retriever: BM25
    last_mod_t: int = -1
    # data: str = ""
    # stemmer: Stemmer.Stemmer | None
    splitter: TextSplitter | None = None
    chunks: list[Chunk] = []
    model_config = {"arbitrary_types_allowed": True}

    @model_validator(mode="after")
    def chunk_it(self) -> None:
        if self.dtype == DataType.MD:
            self.splitter = RecursiveCharacterTextSplitter.from_language(
                language=Language.MARKDOWN,
                chunk_size=self.chunk_size,
                chunk_overlap=50,
                # separators='\n',
                add_start_index=True
            )
        elif self.dtype == DataType.PY:
            self.splitter = RecursiveCharacterTextSplitter.from_language(
                language=Language.PYTHON,
                chunk_size=self.chunk_size,
                chunk_overlap=50,
                add_start_index=True
            )
        # open file, read into the data
        try:
            with open(self.path, mode="r", encoding=self.encoding) as f:
                data = f.read()
            documnets = self.splitter.create_documents(
                [data])
            for doc in documnets:
                start = doc.metadata["start_index"]
                end = start + len(doc.page_content)
                self.chunks.append(
                    Chunk(
                        file_path=self.path,
                        first_character_index=start,
                        last_character_index=end,
                        data_str=doc.page_content
                        )
                    )

        except Exception as e:
            raise ValueError(
                f"Could not open/read/split the file {self.path}.\
                      Error: {str(e)}")

        return self

    # def index_chunks(self, processed_dir: Path) -> None:
    #     for c in self.chunks:
    #         c.index_me(processed_dir, self.stemmer)
    #     ...
