import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class Cliveden(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["C14L", [[0, 0], [0, 1], [0, 2]]],
			["C14RA", [[0, 3], [0, 4], [0, 5]]],
			["C14RB", [[0, 6], [0, 7], [1, 0]]],
			["C12L", [[1, 1], [1, 2], [1, 3]]],
			["C10L", [[1, 4], [1, 5], [1, 6]]],
			["C12R", [[2, 0], [2, 1], [2, 2]]],
			["C10R", [[2, 3], [2, 4], [2, 5]]],
		]

		self.SwitchControls = [
			["CSw13", [[2, 7], [3, 0]]],
			["CSw9", [[3, 1], [3, 6]]],
		]

		self.HandSwitchLocks = [
			["CSw11", [[2, 6]]],
		]

		self.StopRelays = [
			["C13", [[3, 3]]],
			["C23", [[3, 4]]],
			["C12", [[3, 5]]],
		]

		self.SwitchPositions = {
			"CSw13": {"pos": [[0, 2], [0, 3]], "init": 0},
			"CSw11": {"pos": [[0, 4], [0, 5]], "init": 0},
			"CSw9": {"pos": [[0, 6], [0, 7]], "init": 0},
		}

		self.BlockOccupancies = {
			"C13.W": [[1, 0]],
			"C13": [[1, 1]],
			"C13.E": [[1, 2]],
			BlockNameMap["COSCLW"]: [[1, 3]],
			"C12.W": [[1, 4]],
			"C12": [[1, 5]],
			"C23.W": [[1, 6]],
			"C23": [[1, 7]],
			BlockNameMap["COSCLEW"]: [[2, 0]],
			BlockNameMap["COSCLEE"]: [[2, 1]],
			"C22": [[2, 2]],
		}

		self.Breakers = {
			"Green Mtn Stn": [[2, 4]],
			"Sheffield A": [[2, 5]],
			"Green Mtn Yd": [[2, 6]],
			"Hyde Jct": [[2, 7]],
			"Hyde West": [[3, 0]],
			"Hyde East": [[3, 1]],
			"Southport Jct": [[3, 2]],
			"Carlton": [[3, 3]],
			"Sheffield B": [[3, 4]],
		}

		self.TriggeredActions = {
			(2, 7, 1): [[self.address, 0, 2, 1], [self.address, 0, 3, 0]],
			(3, 0, 1): [[self.address, 0, 2, 0], [self.address, 0, 3, 1]],
			(3, 1, 1): [[self.address, 0, 6, 1], [self.address, 0, 7, 0]],
			(3, 6, 1): [[self.address, 0, 6, 0], [self.address, 0, 7, 1]],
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
