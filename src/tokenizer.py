import Stemmer
from .chunk import Chunk
from bm25s import tokenize

_stemmer = Stemmer.Stemmer("english")

def tokenization_fn(input: str | Chunk) -> list[str]:

    if isinstance(input, Chunk):
        if str(input.file_path).endswith("md"):

            return tokenize(
                [input.data_str],
                stopwords="en",
                stemmer=_stemmer,
                show_progress=False,
                return_ids=False
            )
        else:
            return tokenize(
                    [input.data_str],
                    stopwords="en",
                    stemmer=None,
                    show_progress=False,
                    return_ids=False
                )
    else:
        return tokenize(
            [input],
            stopwords="en",
            stemmer=_stemmer,
            show_progress=False,
            return_ids=False
            )
