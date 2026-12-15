from pathlib import Path
from tqdm import tqdm
import os
import chardet
from .datamodels.datamodels import MinimalSource, DataType
# from .pathes import DATA_DIR
import sys
from .source_file import SourceFile
import Stemmer
import bm25s
from .chunk import Chunk
import json
from .tokenizer import tokenization_fn


class Indexer():
    def __init__(self, max_chunk_size: int,
                 raw_dir: Path,
                 processed_dir: Path) -> None:
        self.max_chunk_size = max_chunk_size
        self.raw_dir: Path = raw_dir
        self.processed_dir: Path = processed_dir
        self.files: list[SourceFile] = []
        self.retriever: bm25s.BM25 = bm25s.BM25()

    def build(self) -> None:
        files = self._collect_files()
        print("Found ", len(files), "files")
        # init SourceFilezzz
        self._init_src_flz(files=files)

        # collect all chunks in one place
        all_chunks = [
            chunk for fle in self.files for chunk in fle.chunks
            ]
        print("All chunks", len(all_chunks))

        tokens = []
        chunks_to_keep: list[Chunk] = []
        for chunk in tqdm(all_chunks, desc="Tokenizing chunks", unit="chunk"):
            # tkns = self.tokenize(chunk=chunk)
            tkns = tokenization_fn(chunk)
            # print(tkns)
            # if chunk had any data
            if len(tkns) > 0:
                tokens.extend(tkns)
                chunks_to_keep.append(chunk)
        print("All chunks are tokenized")

        self.retriever.index(tokens, leave_progress=True)
        print("All tokens are indexed")
        # prepare folder
        self.processed_dir.mkdir(parents=True, exist_ok=True)
        self.retriever.save(self.processed_dir / "bm25_index")

        print("BM25 index was saved here: ",
              str(self.processed_dir / "bm25_index"))
        output = [
            c.to_source().model_dump(mode="json") for c in chunks_to_keep
            ]
        with open(self.processed_dir / "chunks_indexes.json", "w") as f:
            json.dump(output, f, indent=4)
            # f.write(str(output))
        print("Chunk indexes were stored here: ",
              str(self.processed_dir / "chunks_indexes.json"))

    def retrieve(self) -> None:
        ...

    # def tokenize(
    #         self, chunk: Chunk | None = None, text: str = ""
    #         ) -> list[str]:
    #     if not text and chunk:
    #         stemmer = None
    #         if str(chunk.file_path).endswith(".md"):
    #             stemmer = Stemmer.Stemmer("english")
    #         return bm25s.tokenize(
    #             [chunk.data_str],
    #             stopwords="en",
    #             stemmer=stemmer,
    #             show_progress=False,
    #             return_ids=False)
    #     else:
    #         stemmer = Stemmer.Stemmer("english")
    #         return bm25s.tokenize(
    #             [text],
    #             stopwords="en",
    #             stemmer=stemmer,
    #             show_progress=False,
    #             return_ids=False)

    def _init_src_flz(self, files: list[Path]) -> None:
        for f in tqdm(files, desc="Processing found files", unit="file"):
            file = SourceFile(
                    path=f[0],
                    encoding=f[1],
                    dtype=f[2],
                    chunk_size=self.max_chunk_size
                )
            self.files.append(file)

    def _collect_files(self) -> list[tuple[Path, str, DataType]]:
        """
        parses raw_dir and returns a list of found files
        """
        md_files = []
        py_files = []
        for folder, _, fls in tqdm(
          os.walk(self.raw_dir),
          desc="Corpus folder inspection",
          unit=" folders",
          ncols=200
          ):
            for file in fls:
                # os.path.join(str(Path(folder)))
                file_path = Path(folder) / file
                encoding = Indexer._detect_encoding(file_path)
                if file.endswith(".md"):
                    md_files.append((file_path, encoding, DataType.MD))
                elif file.endswith(".py"):
                    py_files.append((file_path, encoding, DataType.PY))
        if len(md_files) == 0 and len(py_files) == 0:
            print(
                f"No files found in corpus folder: {self.raw_dir}",
                file=sys.stderr
                )
        return md_files + py_files

    @staticmethod
    def _detect_encoding(file_path: Path):
        with open(file_path, mode='rb') as file:
            detector = chardet.UniversalDetector()
            for line in file:
                detector.feed(line)
                if detector.done:
                    break
            detector.close()
        return detector.result['encoding']
