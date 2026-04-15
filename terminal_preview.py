"""Terminal emulator for the Metro board activity.

Run with:
	python3 terminal_preview.py
	python3 terminal_preview.py --interval 0.2 --frames 120
"""

import argparse
import os
import time


REFRESH_INTERVAL = 0.4
NUM_TRAINS = 3
PAGE_SIZE = 3
DESTINATION_MAX_CHARACTERS = 8
MIN_LABEL_CHARACTERS = 3
HEADING_TEXT = "LN DEST   MIN"

LINE_NAMES = {
	0xFF0000: "RD",
	0x00FF00: "GR",
	0x0000FF: "BL",
	0xFF5500: "OR",
	0xFFFF00: "YL",
	0xAAAAAA: "SV",
}

ANSI_RESET = "\033[0m"
ANSI_BY_LINE = {
	0xFF0000: "\033[31m",  # red
	0x00FF00: "\033[32m",  # green
	0x0000FF: "\033[34m",  # blue
	0xFF5500: "\033[33m",  # orange -> yellow
	0xFFFF00: "\033[93m",  # bright yellow
	0xAAAAAA: "\033[37m",  # silver/white
}

# Same fake train data as code.py.
FAKE_TRAINS = [
	{"line_color": 0xFF0000, "destination": "Shady Grove", "start_minutes": 8, "reset_minutes": 14},
	{"line_color": 0x00FF00, "destination": "Greenbelt", "start_minutes": 5, "reset_minutes": 11},
	{"line_color": 0x0000FF, "destination": "Largo Town Ctr", "start_minutes": 2, "reset_minutes": 9},
	{"line_color": 0xFF5500, "destination": "New Carrolltn", "start_minutes": 11, "reset_minutes": 18},
	{"line_color": 0xFFFF00, "destination": "Mt Vernon Sq", "start_minutes": 7, "reset_minutes": 13},
	{"line_color": 0xAAAAAA, "destination": "Silver Spring", "start_minutes": 4, "reset_minutes": 10},
	{"line_color": 0xFF0000, "destination": "Glenmont", "start_minutes": 9, "reset_minutes": 16},
	{"line_color": 0x0000FF, "destination": "Franconia", "start_minutes": 6, "reset_minutes": 12},
	{"line_color": 0x00FF00, "destination": "Branch Ave", "start_minutes": 3, "reset_minutes": 9},
	{"line_color": 0xFF5500, "destination": "Vienna", "start_minutes": 12, "reset_minutes": 20},
	{"line_color": 0xFFFF00, "destination": "Huntington", "start_minutes": 10, "reset_minutes": 17},
	{"line_color": 0xAAAAAA, "destination": "Wiehle-Reston", "start_minutes": 8, "reset_minutes": 15},
	{"line_color": 0xFF0000, "destination": "Twinbrook", "start_minutes": 5, "reset_minutes": 11},
	{"line_color": 0x0000FF, "destination": "Morgan Blvd", "start_minutes": 7, "reset_minutes": 14},
	{"line_color": 0x00FF00, "destination": "Fort Totten", "start_minutes": 1, "reset_minutes": 8},
]


def clear_screen():
	os.system("cls" if os.name == "nt" else "clear")


class TerminalTrainBoard:
	def __init__(self):
		self.page_start_index = 0
		self._simulated_minutes = [train["start_minutes"] for train in FAKE_TRAINS]

	def refresh_trains(self):
		train_predictions = []
		for i, train in enumerate(FAKE_TRAINS):
			train_predictions.append(
				{
					"line_color": train["line_color"],
					"destination": train["destination"],
					"arrival": str(self._simulated_minutes[i]),
				}
			)

			self._simulated_minutes[i] -= 1
			if self._simulated_minutes[i] < 0:
				self._simulated_minutes[i] = train["reset_minutes"]

		return train_predictions

	def frame_lines(self, use_color):
		train_data = self.refresh_trains()
		lines = [HEADING_TEXT]
		data_len = len(train_data)

		for i in range(NUM_TRAINS):
			data_index = self.page_start_index + (NUM_TRAINS - 1 - i)
			if data_index < data_len:
				train = train_data[data_index]
				lines.append(self._format_row(train, use_color))
			else:
				lines.append("   -------- ---")

		if data_len > 0:
			self.page_start_index = (self.page_start_index + PAGE_SIZE) % data_len

		return lines

	def _format_row(self, train, use_color):
		line = LINE_NAMES.get(train["line_color"], "??")
		destination = train["destination"][:DESTINATION_MAX_CHARACTERS].ljust(DESTINATION_MAX_CHARACTERS)
		minutes = str(train["arrival"]).strip().upper()
		if minutes == "":
			minutes = "--"
		minutes = minutes[:MIN_LABEL_CHARACTERS].rjust(MIN_LABEL_CHARACTERS)
		if use_color:
			color_prefix = ANSI_BY_LINE.get(train["line_color"], "")
			if color_prefix:
				line = f"{color_prefix}{line}{ANSI_RESET}"
		return f"{line} {destination} {minutes}"


def parse_args():
	parser = argparse.ArgumentParser(description="Emulate Metro board activity in terminal.")
	parser.add_argument(
		"--interval",
		type=float,
		default=REFRESH_INTERVAL,
		help="Seconds between refresh frames (default: 0.4).",
	)
	parser.add_argument(
		"--frames",
		type=int,
		default=0,
		help="Stop after N frames (0 = run forever).",
	)
	parser.add_argument(
		"--no-color",
		action="store_true",
		help="Disable ANSI line-color rendering.",
	)
	return parser.parse_args()


def main():
	args = parse_args()
	board = TerminalTrainBoard()
	frame = 0
	while args.frames <= 0 or frame < args.frames:
		frame += 1
		clear_screen()
		print("Metro Board Terminal Emulator (Ctrl+C to stop)")
		print(f"Frame: {frame}")
		print("-" * 24)
		print("\n".join(board.frame_lines(use_color=not args.no_color)))
		time.sleep(max(0.01, args.interval))


if __name__ == "__main__":
	main()
