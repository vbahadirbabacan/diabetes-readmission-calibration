import subprocess
import sys

n_file = "SML_Project.ipynb"

subprocess.run(
    [sys.executable, "-m", "jupyter", "nbconvert",
     "--to", "notebook", "--execute", "--inplace",
     "--ExecutePreprocessor.timeout=-1",
     "--ExecutePreprocessor.kernel_name=python3",
     n_file],
    check=True,
)
print("Done")