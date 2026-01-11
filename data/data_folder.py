from pathlib import Path

from platformdirs import user_data_dir

from data.names import PROGRAM_NAME, AUTHOR_NAME

path_str = user_data_dir(PROGRAM_NAME, AUTHOR_NAME)
# The data folder to store all the data in
data_folder = Path(path_str)

data_folder.mkdir(parents=True, exist_ok=True)
