import unittest
from src.surge_ai.main import print_grid_from_google_doc  # Adjust the import based on the actual function to be tested

class TestPrintGridFromGoogleDoc(unittest.TestCase):

    def test_valid_url(self):
        url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
        # Here you would typically mock the requests.get call and check the output
        # For example, you could use unittest.mock to patch requests.get
        # and assert the printed output matches expected grid output.

    def test_no_table(self):
        url = "https://example.com/no_table"
        # Mock the response to simulate a document without a table
        # Assert that the output is "No table found in doc."

    def test_no_coordinate_data(self):
        url = "https://example.com/no_coordinate_data"
        # Mock the response to simulate a document with a table but no valid data
        # Assert that the output is "No coordinate data found."

if __name__ == '__main__':
    unittest.main()