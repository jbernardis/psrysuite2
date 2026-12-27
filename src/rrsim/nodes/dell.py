import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class Dell(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["D4RA", [[0, 0], [0, 1], [0, 2]]],
			["D4RB", [[0, 3], [0, 4], [0, 5]]],
			["D4L", [[1, 0], [1, 1], [1, 2]]],
			["D6L", [[1, 3], [1, 4], [1, 5]]],
		]

		self.DwarfSignals = [
			["D6RA", [[0, 6]]],
			["D6RB", [[0, 7]]],
		]

		self.Indicators = [
			["LAPX", [[1, 6]]],
		]

		self.SwitchControls = [
			["DSw1", [[2, 3], [2, 4]]],
			["DSw3", [[2, 5], [2, 6]]],
			["DSw7", [[3, 1], [3, 2]]],
			["DSw11", [[3, 3], [3, 4]]],
		]

		self.OccupancyIndicators = [
			["H13", [[1, 7]]],
			["D10", [[2, 0]]],
			["S20", [[2, 1]]],
		]

		self.HandSwitchLocks = [
			["DSw9", [[2, 2]]],
		]

		self.StopRelays = [
			["D20", [[3, 5]]],
			["H23", [[3, 6]]],
			["D11", [[3, 7]]],
		]

		self.SwitchPositions = {
			"DSw1": {"pos": [[0, 0], [0, 1]], "init": 0},
			"DSw3": {"pos": [[0, 2], [0, 3]], "init": 0},
			"DSw7": {"pos": [[0, 6], [0, 7]], "init": 0},
			"DSw9": {"pos": [[1, 0], [1, 1]], "init": 0},
			"DSw11": {"pos": [[1, 2], [1, 3]], "init": 0},
		}

		self.BlockOccupancies = {
			"D20": [[1, 4]],
			"D20.E": [[1, 5]],
			"H23": [[1, 6]],
			"H23.E": [[1, 7]],
			BlockNameMap["DOSVJW"]: [[2, 0]],
			BlockNameMap["DOSVJE"]: [[2, 1]],
			"D11.W": [[2, 2]],
			"D11A": [[2, 3]],
			"D11B": [[2, 4]],
			"D11.E": [[2, 5]],
		}

		self.TriggeredActions = {
			(2, 3, 1): [[self.address, 0, 0, 1], [self.address, 0, 1, 0]],
			(2, 4, 1): [[self.address, 0, 0, 0], [self.address, 0, 1, 1]],
			(2, 5, 1): [[self.address, 0, 2, 1], [self.address, 0, 3, 0]],
			(2, 6, 1): [[self.address, 0, 2, 0], [self.address, 0, 3, 1]],
			(3, 1, 1): [[self.address, 0, 6, 1], [self.address, 0, 7, 0]],
			(3, 2, 1): [[self.address, 0, 6, 0], [self.address, 0, 7, 1]],
			(3, 3, 1): [[self.address, 1, 2, 1], [self.address, 1, 3, 0]],
			(3, 4, 1): [[self.address, 1, 2, 0], [self.address, 1, 3, 1]],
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

		box = self.SwitchControlBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.OccupancyIndBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.StopRelayBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.IndicatorBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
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
		hsz.AddSpacer(5)
		hsz.Add(vsz)
		hsz.AddSpacer(5)

		self.SetSizer(hsz)
		self.Layout()
		self.Fit()

		self.Initialize()

	def Initialize(self):
		for swname in self.SwitchPositions.keys():
			init = self.SwitchPositions[swname]["init"]
			self.SendSwitchPositionValue(swname, init)
