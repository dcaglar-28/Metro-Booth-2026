# DC Metro Board
import time

from config import config
from train_board import TrainBoard
REFRESH_INTERVAL = config['refresh_interval']

# Hardcoded fake train data for local simulation.
FAKE_TRAINS = [
	{
		'line_color': 0xFF0000,
		'destination': 'Shady Grove',
		'start_minutes': 8,
		'reset_minutes': 14
	},
	{
		'line_color': 0x00FF00,
		'destination': 'Greenbelt',
		'start_minutes': 5,
		'reset_minutes': 11
	},
	{
		'line_color': 0x0000FF,
		'destination': 'Largo Town Ctr',
		'start_minutes': 2,
		'reset_minutes': 9
	},
	{
		'line_color': 0xFF5500,
		'destination': 'New Carrolltn',
		'start_minutes': 11,
		'reset_minutes': 18
	},
	{
		'line_color': 0xFFFF00,
		'destination': 'Mt Vernon Sq',
		'start_minutes': 7,
		'reset_minutes': 13
	},
	{
		'line_color': 0xAAAAAA,
		'destination': 'Silver Spring',
		'start_minutes': 4,
		'reset_minutes': 10
	},
	{
		'line_color': 0xFF0000,
		'destination': 'Glenmont',
		'start_minutes': 9,
		'reset_minutes': 16
	},
	{
		'line_color': 0x0000FF,
		'destination': 'Franconia',
		'start_minutes': 6,
		'reset_minutes': 12
	},
	{
		'line_color': 0x00FF00,
		'destination': 'Branch Ave',
		'start_minutes': 3,
		'reset_minutes': 9
	},
	{
		'line_color': 0xFF5500,
		'destination': 'Vienna',
		'start_minutes': 12,
		'reset_minutes': 20
	},
	{
		'line_color': 0xFFFF00,
		'destination': 'Huntington',
		'start_minutes': 10,
		'reset_minutes': 17
	},
	{
		'line_color': 0xAAAAAA,
		'destination': 'Wiehle-Reston',
		'start_minutes': 8,
		'reset_minutes': 15
	},
	{
		'line_color': 0xFF0000,
		'destination': 'Twinbrook',
		'start_minutes': 5,
		'reset_minutes': 11
	},
	{
		'line_color': 0x0000FF,
		'destination': 'Morgan Blvd',
		'start_minutes': 7,
		'reset_minutes': 14
	},
	{
		'line_color': 0x00FF00,
		'destination': 'Fort Totten',
		'start_minutes': 1,
		'reset_minutes': 8
	}
]

_simulated_minutes = [train['start_minutes'] for train in FAKE_TRAINS]

def refresh_trains() -> [dict]:
	global _simulated_minutes

	train_predictions = []
	for i, train in enumerate(FAKE_TRAINS):
		train_predictions.append({
			'line_color': train['line_color'],
			'destination': train['destination'],
			'arrival': str(_simulated_minutes[i])
		})

		_simulated_minutes[i] -= 1
		if _simulated_minutes[i] < 0:
			_simulated_minutes[i] = train['reset_minutes']

	return train_predictions

train_board = TrainBoard(refresh_trains)

while True:
	train_board.refresh()
	time.sleep(REFRESH_INTERVAL)
