import requests
from bs4 import BeautifulSoup


def print_grid_from_google_doc(url: str) -> None:
	"""
	Fetches a published Google Doc containing a table of
	(x-coordinate, Character, y-coordinate) rows, builds a 2-D
	character grid, and prints it so that the characters form
	correctly oriented uppercase block letters.
	"""
	response = requests.get(url)
	response.raise_for_status()

	soup = BeautifulSoup(response.text, "html.parser")
	table = soup.find("table")
	if table is None:
		print("No table found in doc.")
		return

	# Skip the header row
	rows = table.find_all("tr")[1:]

	points = []
	for row in rows:
		cols = row.find_all("td")
		if len(cols) == 3:
			x = int(cols[0].get_text(strip=True))
			char = cols[1].get_text(strip=True)
			y = int(cols[2].get_text(strip=True))
			points.append((x, y, char))

	if not points:
		print("No coordinate data found.")
		return

	max_x = max(point[0] for point in points)
	max_y = max(point[1] for point in points)

	# Grid is indexed [y][x]; fill empty cells with spaces
	grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]
	for x, y, char in points:
		grid[y][x] = char

	# y increases upward, so print from highest y down to 0
	for y in range(max_y, -1, -1):
  		print("".join(grid[y]))


# ------------------------------------------------------------------
# Verification with the supplied URL 
# ------------------------------------------------------------------
if __name__ == "__main__":
	url = (
		"https://docs.google.com/document/d/e/"
		"2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
	)
	print_grid_from_google_doc(url)
