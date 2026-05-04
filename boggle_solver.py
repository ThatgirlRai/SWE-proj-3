"""
NAME: Sarai Prentice
SID: @03136144
"""


class Boggle:
    def __init__(self, grid, dictionary):
        self.grid = grid
        self.dictionary = dictionary
        self.solutions = []
        self.words = set()
        self.prefixes = set()

        self.setGrid(grid)
        self.setDictionary(dictionary)

        if self.grid:
            self.solve()

    def setGrid(self, grid):
        if not grid or not isinstance(grid, list):
            self.grid = []
            return

        self.grid = [[str(cell).upper() for cell in row] for row in grid]

    def setDictionary(self, dictionary):
        self.dictionary = [word.upper() for word in dictionary]

        for word in self.dictionary:
            if len(word) >= 3:
                self.words.add(word)

                for i in range(1, len(word) + 1):
                    self.prefixes.add(word[:i])

    def getSolution(self):
        return self.solutions

    def solve(self):
        found_words = set()

        for row in range(len(self.grid)):
            for col in range(len(self.grid[row])):
                self.search(row, col, "", set(), found_words)

        self.solutions = sorted(found_words)

    def search(self, row, col, current_word, visited, found_words):
        if not self.is_valid_position(row, col):
            return

        if (row, col) in visited:
            return

        new_word = current_word + self.grid[row][col]

        if new_word not in self.prefixes:
            return

        if new_word in self.words:
            found_words.add(new_word)

        visited.add((row, col))

        for row_change in [-1, 0, 1]:
            for col_change in [-1, 0, 1]:
                if row_change != 0 or col_change != 0:
                    self.search(
                        row + row_change,
                        col + col_change,
                        new_word,
                        visited.copy(),
                        found_words
                    )

    def is_valid_position(self, row, col):
        return (
            row >= 0
            and row < len(self.grid)
            and col >= 0
            and col < len(self.grid[row])
        )


def main():
    grid = [
        ["T", "W", "Y", "R"],
        ["E", "N", "P", "H"],
        ["G", "Z", "Qu", "R"],
        ["O", "N", "T", "A"]
    ]

    dictionary = [
        "art", "ego", "gent", "get", "net", "new", "newt",
        "prat", "pry", "qua", "quart", "quartz", "rat",
        "tar", "tarp", "ten", "went", "wet", "arty",
        "rhr", "not", "quar"
    ]

    mygame = Boggle(grid, dictionary)
    print(mygame.getSolution())


if __name__ == "__main__":
    main()
