"""utils.py 모듈에 대한 단위 테스트."""

import unittest

from utils import calculate_average, get_user_name


class TestCalculateAverage(unittest.TestCase):
    """calculate_average 함수 테스트."""

    def test_integers(self):
        self.assertEqual(calculate_average([1, 2, 3]), 2.0)

    def test_returns_float(self):
        self.assertIsInstance(calculate_average([2, 4]), float)

    def test_floats(self):
        self.assertAlmostEqual(calculate_average([0.1, 0.2, 0.3]), 0.2)

    def test_single_element(self):
        self.assertEqual(calculate_average([5]), 5.0)

    def test_negative_numbers(self):
        self.assertEqual(calculate_average([-1, -2, -3]), -2.0)

    def test_mixed_sign(self):
        self.assertEqual(calculate_average([-5, 5]), 0.0)

    def test_tuple_input(self):
        self.assertEqual(calculate_average((10, 20, 30)), 20.0)

    def test_empty_list(self):
        self.assertEqual(calculate_average([]), 0.0)

    def test_empty_tuple(self):
        self.assertEqual(calculate_average(()), 0.0)

    def test_none(self):
        self.assertEqual(calculate_average(None), 0.0)

    def test_non_numeric_raises(self):
        with self.assertRaises(TypeError):
            calculate_average(["a", "b"])  # type: ignore[arg-type]


class TestGetUserName(unittest.TestCase):
    """get_user_name 함수 테스트."""

    def test_lowercase_name(self):
        self.assertEqual(get_user_name({"name": "alice"}), "ALICE")

    def test_already_uppercase(self):
        self.assertEqual(get_user_name({"name": "BOB"}), "BOB")

    def test_mixed_case_with_extra_keys(self):
        user = {"name": "Charlie", "age": 30}
        self.assertEqual(get_user_name(user), "CHARLIE")

    def test_non_ascii_name(self):
        self.assertEqual(get_user_name({"name": "김철수"}), "김철수")

    def test_empty_name(self):
        self.assertEqual(get_user_name({"name": ""}), "")

    def test_none(self):
        self.assertEqual(get_user_name(None), "")

    def test_non_dict_inputs(self):
        for value in ("alice", 123, ["name", "alice"], ("name",)):
            with self.subTest(value=value):
                result = get_user_name(value)  # type: ignore[arg-type]
                self.assertEqual(result, "")

    def test_missing_name_key(self):
        self.assertEqual(get_user_name({"age": 30}), "")

    def test_empty_dict(self):
        self.assertEqual(get_user_name({}), "")

    def test_non_string_name(self):
        for value in (None, 123, ["alice"], {"first": "alice"}):
            with self.subTest(value=value):
                self.assertEqual(get_user_name({"name": value}), "")


if __name__ == "__main__":
    unittest.main()
