from pydantic import BaseModel, Field, model_validator, ConfigDict
import uuid
from enum import Enum

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter, \
                                        RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from pathlib import Path


class DataType(Enum):
    MD = "md"
    PY = "py"


class MinimalSource(BaseModel):
    """
    MinimalSource model represents a single source of information.
    """

    file_path: Path
    first_character_index: int
    last_character_index: int

    def __str__(self) -> str:
        return f"{
            str(self.file_path)} [{
                self.first_character_index}:{
                    self.last_character_index}]"


#  represent an unanswered question
class UnansweredQuestion(BaseModel):
    question_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    question: str


#  represent an answered question
class AnsweredQuestion(UnansweredQuestion):
    sources: list[MinimalSource]
    answer: str


# RagDataset model represents a dataset of RAG questions:
class RagDataset(BaseModel):
    rag_questions: list[AnsweredQuestion | UnansweredQuestion]


# models represent the search results
class MinimalSearchResults(BaseModel):
    question_id: str
    question: str
    retrieved_sources: list[MinimalSource]


# models represent the answer
class MinimalAnswer(MinimalSearchResults):
    answer: str


# StudentSearchResults models represent search results
class StudentSearchResults(BaseModel):
    search_results: list[MinimalSearchResults]
    k: int


# StudentSearchResultsAndAnswer models represent search results with answers
class StudentSearchResultsAndAnswer(BaseModel):
    search_results: list[MinimalAnswer]
    k: int
