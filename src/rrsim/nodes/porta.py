import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class PortA(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.SlowSignals = [
			["PA12R", [[0, 0], [0, 1]]],
			["PA10RA", [[0, 2], [0, 3]]],
			["PA10RB", [[0, 5], [0, 6]]],
			["PA8R", [[0, 7], [1, 0]]],
			["PA6R", [[1, 2], [1, 3]]],
			["PA4RA", [[1, 4], [1, 5]]],
			["PA4RB", [[1, 7], [2, 0]]],
			["P10L", [[2, 5], [2, 6]]],
			["P40.sem", [[8, 5], [8, 6]]],
		]

		self.DwarfSignals = [
			["PA12LA", [[0, 4]]],
			["PA12LB", [[1, 1]]],
			["PA12LC", [[1, 6]]],
			["PA8L", [[2, 1]]],
			["PA6LA", [[2, 2]]],
			["PA6LB", [[2, 3]]],
			["PA6LC", [[2, 4]]],
		]

		self.SignalIndicators = [
			["PA4", [[2, 7], [3, 0], [3, 1]]],
			["PA6", [[3, 2], [3, 3], [3, 4]]],
			["PA8", [[3, 5], [3, 6], [3, 7]]],
			["PA10", [[4, 0], [4, 1], [4, 2]]],
			["PA12", [[4, 3], [4, 4], [4, 5]]],
			["PA32", [[4, 6], [4, 7], [5, 0]]],
			["PA34", [[5, 1], [5, 2], [5, 3]]],
		]

		self.OccupancyIndicators = [
			["P21", [[5, 4]]],
			["P40", [[5, 5]]],
			["P50", [[5, 6]]],
			["P11", [[5, 7]]],
			# ["P21", [[6, 0]]],
		]

		self.BreakerIndicators = [
			["Parson's Jct", [[6, 1]]],
			["Southport", [[6, 2]]],
			["Lavin Yard", [[6, 3]]],
		]

		self.SwitchLocks = [
			["PASw1", [[6, 4]]],
			["PASw3", [[6, 5]]],
			["PASw5", [[6, 6]]],
			["PASw7", [[6, 7]]],
			["PASw9", [[7, 0]]],
			["PASw11", [[7, 1]]],
			["PASw15", [[7, 2]]],
			["PASw19", [[7, 3]]],
			["PASw21", [[7, 4]]],
			["PASw23", [[7, 5]]],
			["PASw31", [[7, 6]]],
			["PASw33", [[7, 7]]],
			["PASw35", [[8, 0]]],
			["PASw37", [[8, 1]]],
		]

		self.StopRelays = [
			["P10", [[8, 2]]],
			["P40", [[8, 3]]],
			["P31", [[8, 4]]],
		]

		self.SwitchPositions = {
			"PASw1": {"pos": [[0, 0], [0, 1]], "init": 0},
			"PASw3": {"pos": [[0, 2], [0, 3]], "init": 0},
			"PASw5": {"pos": [[0, 4], [0, 5]], "init": 0},
			"PASw7": {"pos": [[0, 6], [0, 7]], "init": 0},
			"PASw9": {"pos": [[1, 0], [1, 1]], "init": 0},
			"PASw11": {"pos": [[1, 2], [1, 3]], "init": 0},
			"PASw13": {"pos": [[1, 4], [1, 5]], "init": 0},
			"PASw15": {"pos": [[1, 6], [1, 7]], "init": 0},
			"PASw17": {"pos": [[2, 0], [2, 1]], "init": 0},
			"PASw19": {"pos": [[2, 2], [2, 3]], "init": 0},
			"PASw21": {"pos": [[2, 4], [2, 5]], "init": 0},
			"PASw23": {"pos": [[2, 6], [2, 7]], "init": 0},
		}

		self.BlockOccupancies = {
			"P1": [[3, 0]],
			"P2": [[3, 1]],
			"P3": [[3, 2]],
			"P4": [[3, 3]],
			"P5": [[3, 4]],
			"P6": [[3, 5]],
			"P7": [[3, 6]],
			BlockNameMap["POSSP1"]: [[3, 7]],

			BlockNameMap["POSSP2"]: [[4, 0]],
			BlockNameMap["POSSP3"]: [[4, 1]],
			BlockNameMap["POSSP4"]: [[4, 2]],
			BlockNameMap["POSSP5"]: [[4, 3]],
			"P10": [[4, 4]],
			"P10.E": [[4, 5]],
		}

		self.SignalLevers = {
			"PA4": [[4, 6], [4, 7], [5, 0]],
			"PA6": [[5, 1], [5, 2], [5, 3]],
			"PA8": [[5, 4], [5, 5], [5, 6]],
			"PA10": [[5, 7], [6, 0], [6, 1]],
			"PA12": [[6, 2], [6, 3], [6, 4]],
			"PA32": [[6, 5], [6, 6], [6, 7]],
			"PA34": [[7, 0], [7, 1], [7, 2]],
		}

		self.Toggles = {
			"PA Release": [[7, 3]],
		}

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.OBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.SignalBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.SignalIndBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.OccupancyIndBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.BreakerIndBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.StopRelayBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
		vsz.AddSpacer(5)

		box = self.SwitchLockBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.IBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.SwitchPositionBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.BlockOccupancyBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.SignalLeverBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.ToggleBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		hsz.AddSpacer(5)
		hsz.Add(vsz)
		hsz.AddSpacer(5)

		self.SetSizer(hsz)
		self.Layout()
		self.Fit()

		self.Initialize()

	def Initialize(self):
		pass
		# for swname in self.SwitchPositions.keys():
		# 	init = self.SwitchPositions[swname]["init"]
		# 	self.SendSwitchPositionValue(swname, init)
