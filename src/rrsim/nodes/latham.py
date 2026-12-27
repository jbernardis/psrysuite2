import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class Latham(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["L4R", [[1, 2], [1, 3], [1, 4]]],
			["L6RA", [[1, 6], [1, 7], [2, 0]]],
			["L6L", [[2, 5], [2, 6], [2, 7]]],
			["L8L", [[3, 0], [3, 1], [3, 2]]],
		]

		self.DwarfSignals = [
			["L6RB", [[1, 5]]],
			["L8R", [[2, 1]]],
			["L4L", [[2, 4]]],
		]

		self.SwitchControls = [
			["LSw1", [[0, 0], [0, 1]]],
			["LSw3", [[0, 2], [0, 3]]],
			["LSw5", [[0, 4], [0, 5]]],
			["LSw7", [[0, 7], [0, 6]]],
			["LSw9", [[1, 0], [1, 1]]],
		]

		self.OccupancyIndicators = [
			["L10", [[3, 3]]],
			["L31", [[3, 4]]],
			["P11", [[3, 5]]],
		]

		self.StopRelays = [
			["L20", [[3, 6]]],
			["P21", [[3, 7]]],
			["L11", [[4, 0]]],
			["L21", [[4, 1]]],
		]

		self.SwitchPositions = {
			"LSw1": {"pos": [[0, 0], [0, 1]], "init": 0},
			"LSw3": {"pos": [[0, 2], [0, 3]], "init": 0},
			"LSw5": {"pos": [[0, 4], [0, 5]], "init": 0},
			"LSw7": {"pos": [[0, 6], [0, 7]], "init": 0},
			"LSw9": {"pos": [[1, 0], [1, 1]], "init": 0},
		}

		self.BlockOccupancies = {
			"L11.W": [[2, 1]],
			"L11": [[2, 2]],
			"L20": [[1, 2]],
			"L20.E": [[1, 3]],
			"L21.W": [[2, 3]],
			"L21": [[2, 4]],
			"L21.E": [[2, 5]],
			"P21": [[1, 4]],
			"P21.E": [[1, 5]],
			BlockNameMap["LOSLAW"]: [[1, 6]],
			BlockNameMap["LOSLAM"]: [[1, 7]],
			BlockNameMap["LOSLAE"]: [[2, 0]],
		}

		self.Breakers = {
			"Cliveden": [[2, 6]],
			"Latham": [[2, 7]],
			"Cornell": [[3, 0]],
			"Parsons": [[3, 1]],
			"South Jct": [[3, 2]],
			"Circus Jct": [[3, 3]],
			"Southport": [[3, 4]],
			"Lavin Yd": [[3, 5]],
			"Rev P31": [[3, 6]],
			"Rev P41": [[3, 7]],
			"Rev P50": [[4, 0]],
			"Rev C22/C23": [[4, 1]],
		}

		self.TriggeredActions = {
			(0, 0, 1): [[self.address, 0, 0, 1], [self.address, 0, 1, 0]],
			(0, 1, 1): [[self.address, 0, 0, 0], [self.address, 0, 1, 1]],
			(2, 2, 1): [[self.address, 0, 2, 1], [self.address, 0, 3, 0]],
			(0, 3, 1): [[self.address, 0, 2, 0], [self.address, 0, 3, 1]],
			(0, 4, 1): [[self.address, 0, 4, 1], [self.address, 0, 5, 0]],
			(0, 5, 1): [[self.address, 0, 4, 0], [self.address, 0, 5, 1]],
			(0, 7, 1): [[self.address, 0, 6, 1], [self.address, 0, 7, 0]],
			(0, 6, 1): [[self.address, 0, 6, 0], [self.address, 0, 7, 1]],
			(1, 0, 1): [[self.address, 1, 0, 1], [self.address, 1, 1, 0]],
			(1, 1, 1): [[self.address, 1, 0, 0], [self.address, 1, 1, 1]],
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
