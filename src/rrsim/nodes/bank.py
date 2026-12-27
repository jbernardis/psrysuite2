import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class Bank(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["C24L", [[0, 1], [0, 2], [0, 3]]],
			["C24R", [[0, 4], [0, 5], [0, 6]]],
			["C22R", [[0, 7], [1, 0], [1, 1]]],
			["C18LB", [[1, 3], [1, 4], [1, 5]]],
			["C18R", [[1, 6], [1, 7], [2, 0]]],
		]

		self.DwarfSignals = [
			["C22L", [[0, 0]]],
			["C18LA", [[1, 2]]],
		]

		self.OccupancyIndicators = [
			["B10", [[2, 1]]],
			["C13", [[2, 2]]],
		]

		self.SwitchControls = [
			["CSw23", [[2, 5], [2, 6]]],
			["CSw17", [[2, 7], [3, 0]]],
		]

		self.HandSwitchLocks = [
			["CSw21AB", [[2, 3]]],
			["CSw19", [[2, 4]]],
		]

		self.StopRelays = [
			["B20", [[3, 1]]],
			["B11", [[3, 2]]],
			["B21", [[3, 3]]],
		]

		self.BreakerIndicators = [
			["Bank", [[3, 4]]],
		]

		self.Indicators = [
			["C24L", [[3, 5]]],
		]

		self.SwitchPositions = {
			"CSw23": {"pos": [[0, 0], [0, 1]], "init": 0},
			"CSw21a": {"pos": [[0, 2], [0, 3]], "init": 0},
			"CSw21b": {"pos": [[0, 4], [0, 5]], "init": 0},
			"CSw19": {"pos": [[0, 6], [0, 7]], "init": 0},
			"CSw17": {"pos": [[1, 0], [1, 1]], "init": 0},
		}

		self.BlockOccupancies = {
			"B20": [[1, 2]],
			"B20.E": [[1, 3]],
			BlockNameMap["BOSWW"]: [[1, 4]],
			BlockNameMap["BOSWE"]: [[1, 5]],
			"B11.W": [[1, 6]],
			"B11": [[1, 7]],
			"B21.W": [[2, 0]],
			"B21": [[2, 1]],
			"B21.E": [[2, 2]],
			BlockNameMap["BOSE"]: [[2, 3]],
		}

		self.Breakers = {
			"Bank": [[2, 4]],
			"Kale": [[2, 5]],
			"Waterman": [[2, 6]],
			"Engine Yard": [[2, 7]],
			"East End Jct": [[3, 0]],
			"Shore": [[3, 1]],
			"Rocky Hill": [[3, 2]],
			"Harper's Ferry": [[3, 3]],
			"Block Y30": [[3, 4]],
			"Block Y81": [[3, 5]],
		}

		self.TriggeredActions = {
			(2, 5, 1): [[self.address, 0, 0, 1], [self.address, 0, 1, 0]],
			(2, 6, 1): [[self.address, 0, 0, 0], [self.address, 0, 1, 1]],
			(2, 7, 1): [[self.address, 1, 0, 1], [self.address, 1, 1, 0]],
			(3, 0, 1): [[self.address, 1, 0, 0], [self.address, 1, 1, 1]],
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

		box = self.HandSwitchLockBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.StopRelayBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.OccupancyIndBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.BreakerIndBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.IndicatorBox(lbl="Other Indicators")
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

		box = self.BreakerBox()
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
			
		for brkname in self.Breakers.keys():
			self.SendBreakerValue(brkname, 1)
