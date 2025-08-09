import os
import json
import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from scraper import load_config


def test_config_load():
    """Test if the YAML config loads and contains expected categories."""
    config = load_config()
    assert "categories" in config
    assert isinstance(config["categories"], dict)
    assert "tiles" in config["categories"]


def test_output_file():
    """Test if materials.json exists and contains valid product entries."""
    path = "data/materials.json"
    assert os.path.exists(path), f"{path} not found"

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert isinstance(data, list)
    assert len(data) > 0, "No data found"
    for item in data:
        assert "name" in item, "Missing 'name'"
        assert "price" in item, "Missing 'price'"
        assert "url" in item, "Missing 'url'"
        assert "category" in item, "Missing 'category'"
