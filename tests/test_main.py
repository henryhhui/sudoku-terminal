import unittest

import main


class SudokuTests(unittest.TestCase):
    def test_generated_puzzle_has_difficulty_blanks(self):
        for difficulty, (_, expected_blanks) in main.DIFFICULTIES.items():
            puzzle = main.generate_sudoku_board(int(difficulty))
            actual_blanks = sum(value == "_" for row in puzzle for value in row)
            self.assertGreaterEqual(actual_blanks, 0)
            self.assertLessEqual(actual_blanks, expected_blanks)

    def test_generated_puzzle_has_unique_solution(self):
        for difficulty in (1, 2, 3):
            puzzle, solution = main.generate_sudoku_puzzle(difficulty)
            self.assertEqual(main.count_solutions(puzzle), 1)
            self.assertTrue(main.is_board_complete(solution))
            for row in range(main.BOARD_SIZE):
                for col in range(main.BOARD_SIZE):
                    if puzzle[row][col] != "_":
                        self.assertEqual(puzzle[row][col], solution[row][col])

    def test_completion_rejects_filled_but_wrong_solution(self):
        puzzle, solution = main.generate_sudoku_puzzle(1)
        wrong = [row.copy() for row in solution]
        wrong[0][0], wrong[0][1] = wrong[0][1], wrong[0][0]
        self.assertFalse(main.is_board_complete(wrong, solution))

    def test_fixed_values_form_valid_solution(self):
        puzzle = main.generate_sudoku_board(1)
        fixed_values = [
            value
            for row in puzzle
            for value in row
            if value != "_"
        ]
        self.assertTrue(all(1 <= value <= 9 for value in fixed_values))

        for row in puzzle:
            values = [value for value in row if value != "_"]
            self.assertEqual(len(values), len(set(values)))

        for col in range(main.BOARD_SIZE):
            values = [
                puzzle[row][col]
                for row in range(main.BOARD_SIZE)
                if puzzle[row][col] != "_"
            ]
            self.assertEqual(len(values), len(set(values)))

    def test_move_validation_rejects_row_column_conflict(self):
        board = [
            [0 for _ in range(main.BOARD_SIZE)]
            for _ in range(main.BOARD_SIZE)
        ]
        board[0][0] = 5
        self.assertFalse(main.is_valid_placement(board, 0, 1, 5))
        self.assertFalse(main.is_valid_placement(board, 1, 0, 5))

    def test_move_validation_allows_replacing_existing_editable_value(self):
        board = [
            [0 for _ in range(main.BOARD_SIZE)]
            for _ in range(main.BOARD_SIZE)
        ]
        board[0][1] = 5
        self.assertTrue(main.is_valid_placement(board, 0, 1, 5))

    def test_move_validation_rejects_out_of_range_numbers(self):
        board = [
            [0 for _ in range(main.BOARD_SIZE)]
            for _ in range(main.BOARD_SIZE)
        ]
        self.assertFalse(main.is_valid_placement(board, 0, 0, 0))
        self.assertFalse(main.is_valid_placement(board, 0, 0, 10))

    def test_generated_puzzles_remain_valid_and_unique(self):
        for difficulty in (1, 2, 3):
            for _ in range(20):
                puzzle, solution = main.generate_sudoku_puzzle(difficulty)
                self.assertEqual(main.count_solutions(puzzle), 1)
                self.assertTrue(main.is_board_complete(solution))
                for row in range(main.BOARD_SIZE):
                    for col in range(main.BOARD_SIZE):
                        if puzzle[row][col] != "_":
                            self.assertEqual(
                                puzzle[row][col],
                                solution[row][col],
                            )

    def test_horizontal_border_has_fixed_width(self):
        normal = main.make_horizontal_border("normal")
        top = main.make_horizontal_border("top")
        middle = main.make_horizontal_border("middle")
        bottom = main.make_horizontal_border("bottom")

        self.assertEqual(len(normal), 37)
        self.assertEqual(len(top), 37)
        self.assertEqual(len(middle), 37)
        self.assertEqual(len(bottom), 37)
        self.assertTrue(normal.startswith("╟") and normal.endswith("╢"))
        self.assertIn("╫", normal)
        self.assertEqual(normal, "╟───┼───┼───╫───┼───┼───╫───┼───┼───╢")
        self.assertEqual(normal.count("─"), 27)
        self.assertTrue(top.startswith("╔") and top.endswith("╗"))
        self.assertTrue(middle.startswith("╠") and middle.endswith("╣"))
        self.assertIn("╬", middle)
        self.assertEqual(middle.count("═"), 27)
        self.assertTrue(bottom.startswith("╚") and bottom.endswith("╝"))

    def test_selected_section_helpers(self):
        same_row, same_col, same_box = main.is_in_selected_section(
            4, 1, 4, 2
        )
        self.assertTrue(same_row)
        self.assertFalse(same_col)
        self.assertTrue(same_box)

        same_row, same_col, same_box = main.is_in_selected_section(
            8, 8, 4, 2
        )
        self.assertFalse(same_row)
        self.assertFalse(same_col)
        self.assertFalse(same_box)

    def test_invalid_difficulty_is_rejected(self):
        with self.assertRaises(ValueError):
            main.generate_sudoku_puzzle(4)


if __name__ == "__main__":
    unittest.main()
