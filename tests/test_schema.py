import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

from repository import load_parameters


class SchemaTests(unittest.TestCase):
    def test_all_records_match_schema(self) -> None:
        root = Path(__file__).resolve().parents[1]
        schema = json.loads((root / "schema" / "parameter.schema.json").read_text("utf-8"))
        validator = Draft202012Validator(schema)
        for record in load_parameters():
            errors = list(validator.iter_errors(record))
            self.assertEqual(errors, [], f"{record['id']}: {errors}")


if __name__ == "__main__":
    unittest.main()
