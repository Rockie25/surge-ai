import requests  # Sends the web request to download the published document.
from bs4 import BeautifulSoup  # Parses the document's HTML table.


def print_grid_from_google_doc(url: str) -> None:
	"""
	Fetches a published Google Doc containing a table of
	(x-coordinate, Character, y-coordinate) rows, builds a 2-D
	character grid, and prints it so that the characters form
	correctly oriented uppercase block letters.
	"""
	# Download the published Google Doc as HTML.
	response = requests.get(url)
	# Stop immediately if the server returned an error response.
	response.raise_for_status()

	# Convert the downloaded HTML text into a searchable document tree.
	soup = BeautifulSoup(response.text, "html.parser")
	# Locate the table that contains the coordinate and character data.
	table = soup.find("table")
	if table is None:
		# Exit cleanly when the document does not contain a table.
		print("No table found in doc.")
		return

	# Get all table rows and skip the first row, which contains column headings.
	rows = table.find_all("tr")[1:]

	# Store each valid row as an (x, y, character) tuple.
	points = []
	for row in rows:
		# Read the cells in the current row.
		cols = row.find_all("td")
		if len(cols) == 3:
			# Convert the coordinate cells from text to integers.
			x = int(cols[0].get_text(strip=True))
			char = cols[1].get_text(strip=True)
			y = int(cols[2].get_text(strip=True))
			points.append((x, y, char))

	if not points:
		# Exit if no rows contained the expected three cells.
		print("No coordinate data found.")
		return

	# Find the grid dimensions from the largest coordinates in the data.
	max_x = max(point[0] for point in points)
	max_y = max(point[1] for point in points)

	# Create a blank grid addressed as grid[y][x].
	# Empty positions are spaces so the output keeps its shape.
	grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]
	for x, y, char in points:
		# Place each character at its coordinate in the grid.
		grid[y][x] = char

	# The source coordinates increase upward, so print rows from top to bottom.
	for y in range(max_y, -1, -1):
		print("".join(grid[y]))


# ------------------------------------------------------------------
# Verification with the supplied URL 
# ------------------------------------------------------------------
if __name__ == "__main__":
	# Use the published document as the input when this file is run directly.
	url = (
		"https://docs.google.com/document/d/e/"
		"2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
	)
	# Fetch, build, and display the character grid.
	print_grid_from_google_doc(url)
