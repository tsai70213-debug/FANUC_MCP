import unittest

from repository import get_parameter, load_parameters, search_parameters


class RepositoryTests(unittest.TestCase):
    def test_expected_parameter_numbers(self) -> None:
        numbers = {item["parameter"]["parameter_no"] for item in load_parameters()}
        self.assertEqual(numbers, {1660, 1735, 1769, 1783, 19539})

    def test_19539_remains_unresolved_without_definition(self) -> None:
        record = get_parameter(19539)
        self.assertIsNotNone(record)
        assert record is not None
        self.assertEqual(record["parameter"]["status"], "unresolved")
        self.assertIsNone(record["parameter"]["name"])
        self.assertIsNone(record["description"]["summary"])
        self.assertEqual(record["source"]["extraction_status"], "unresolved_parameter")

    def test_search(self) -> None:
        self.assertEqual(
            [item["parameter"]["parameter_no"] for item in search_parameters("時間常數")],
            [1769],
        )


if __name__ == "__main__":
    unittest.main()
