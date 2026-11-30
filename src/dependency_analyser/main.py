
import logging
from pathlib import Path
import tomllib

class  Directory:
    def __init__(
        self
    ) -> None:
        self.logger = logging.getLogger(__name__)
        
    def get_sub_dir_toml(self) -> dict[str, Path]:
        signal = False
        extra_text = ""
        while not signal:
            signal_dir = False
            signal_file = False
            # Prompt in a directory 
            dir_name = input(f"{extra_text}Enter in directory name: ")
            # Make it into an object
            dir_obj = Path(dir_name)
            # Validate the directory
            validation_path = ""
            try:
                validation_path = dir_obj.expanduser().resolve()
            except (OSError, RuntimeError, ValueError) as e:
                # Handle invalid path, permissions, or symlink loops
                self.logger.debug(f"Path resolution failed: {e}")
                continue
            reason_dir = "The direcory does not exist"
            reason_file = "Path is not a directory"
            if not validation_path.exists():
                self.logger.debug(f"{reason_dir}: {validation_path}")
                signal_dir = True
            if not validation_path.is_dir():
                self.logger.debug(f"{reason_file}: {validation_path}") # it is a file
                signal_file = True
            if (signal_dir == signal_file and signal_dir == False):
                signal = True
            else:
                extra_text = "Directory rejected. "

                   
        # Use the name to  get a list of sub-directories
        sub_dirs = [entry for entry in dir_obj.iterdir() if entry.is_dir()]
        name_sub_dir_dict = {}
        for sub_dir in sub_dirs:
            # A collection of toml files and their directory path
            # sub_dir_toml_dict[sub_dir]["toml"] 
            toml_path = next(sub_dir.glob("*.toml"), None)
            # Now we loop through the dict and extract project information
            if toml_path is not None:
                with open(toml_path , "rb") as buff_reader:
                    # Pulls the data out of the BufferedReader
                    toml_data = tomllib.load(buff_reader)
                    # Add to dict
                    project_name = toml_data.get("project", {}).get("name")
                    name_sub_dir_dict[project_name] = sub_dir
        return name_sub_dir_dict


if __name__ == "__main__":

    directory_instance = Directory()
    avail_toml_file = directory_instance.get_sub_dir_toml()
    print(avail_toml_file)

# /Users/barbara/Documents/Work/Innovation/dependency_analyser/sample_repositories