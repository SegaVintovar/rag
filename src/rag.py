from .datamodels.datamodels import MinimalSource, \
    UnansweredQuestion, AnsweredQuestion, \
    RagDataset, MinimalSearchResults, \
    MinimalAnswer, StudentSearchResults, \
    StudentSearchResultsAndAnswer
import fire
import ast
from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter


class Chunk(MinimalSource):
    ...


class ChunkingStrategy():
    """
    Cause I need to chunk .py and .md,
    they need two different strategies
    """
    pass


class MdChunckingStrategy(ChunkingStrategy):
    ...


class PyChunkingStrategy(ChunkingStrategy):
    ...
