from pathlib import Path
from unittest.mock import patch

from src.dependency_analyser.main import Directory

def test_get_sub_dir_toml():
    # Arrange: create a sample directory and TOML file
    tmp_path = Path("/Users/barbara/Documents/Work/Innovation/dependency_analyser/sample_repositories").resolve()
    repo_dir = tmp_path/"dish-simulators"

    # Act: mock input() to return the temporary directory
    with patch("builtins.input", return_value=str(tmp_path)):
        directory = Directory()
        result = directory.get_sub_dir_toml()

    # Assert
    assert result["dish-simulators"]
    assert result["dish-simulators"] == repo_dir
