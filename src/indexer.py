from pathlib import Path
from tqdm import tqdm
import os
import chardet
from .datamodels.datamodels import MinimalSource, DataType
from .pathes import DATA_DIR
import sys
from .source_file import SourceFile


class Indexer():
    def __init__(self, max_chunk_size: int,
                 raw_dir: Path,
                 processed_dir: Path) -> None:
        self.max_chunk_size = max_chunk_size
        self.raw_dir: Path = raw_dir
        self.processed_dir: Path = processed_dir
        self.files: list[SourceFile] = []

    def build(self) -> None:
        files = self._collect_files()
        print("Found ", len(files), "files")
        # init SourceFilezzz
        for f in tqdm(files, desc="Precessing found files"):
            self.files.append(
                SourceFile(
                    path=f[0],
                    encoding=f[1],
                    dtype=f[2],
                    chunk_size=self.max_chunk_size,
                    
                )
            )
        ...

    def save_n_export(self) -> None:
        ...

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
