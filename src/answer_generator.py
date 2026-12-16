from transformers import AutoTokenizer, AutoModelForCausalLM
from pathlib import Path
from .datamodels.datamodels import StudentSearchResultsAndAnswer, 

class AnswerGen():
    def __init__(
            self,
            model_path: Path,
            search_result_path: Path,
            path_to_answers
            ) -> None:
        self.model_path = model_path
        self.search_result_path = search_result_path
        self.path_to_answers = path_to_answers

    def generate(self) -> None:
        ...