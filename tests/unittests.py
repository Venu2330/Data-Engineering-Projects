import unittest
import pandas as pd
import ast
from datetime import datetime

class TestProject1Pipeline(unittest.TestCase):

    def setUp(self):
        #  data from project_1_clean  CSV
        self.df = pd.read_csv ("Project_1_clean.csv")

    def test_normalization_creates_columns(self):
        # Check that 'id' column exists after normalization
        self.assertIn("id", self.df.columns)

    def test_run_timestamp_added(self):
        self.assertIn("run_timestamp", self.df.columns)

    def test_drop_duplicates(self):
        self.assertEqual(self.df["id"].nunique(),len(self.df["id"]), "Duplicates IDs Found in CSV")

if __name__ == "__main__":
    unittest.main()
