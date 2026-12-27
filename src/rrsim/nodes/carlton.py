import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class Carlton(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["L16R", [[0, 0], [0, 1], [0, 2]]],
			["L14R", [[0, 4], [0, 5], [0, 6]]],
			["L18L", [[1, 0], [1, 1], [1, 2]]],
			["S21E", [[2, 3], [2, 4], [2, 5]]],
			["N20W", [[2, 6], [2, 7], [3, 0]]],
			["S11E", [[3, 4], [3, 5], [3, 6]]],
			["N10W", [[3, 7], [4, 0], [4, 1]]],
		]

		self.DwarfSignals = [
			["L18R", [[0, 3]]],
			["L14L", [[0, 7]]],
		]

		self.SwitchControls = [
			["LSw15", [[1, 5], [1, 6]]],
			["LSw17", [[1, 7], [2, 0]]],
		]

		self.StopRelays = [
			["L31", [[2, 1]]],
			["D10", [[2, 2]]],
			["S21", [[4, 2]]],
			["N25", [[4, 3]]],
		]

		self.HandSwitchLocks = [
			["LSw11", [[1, 3]]],
			["LSw13", [[1, 4]]],
		]

		self.SwitchPositions = {
			"Lsw11": {"pos": [[0, 0], [0, 1]], "init": 0},
			"Lsw13": {"pos": [[0, 2], [0, 3]], "init": 0},
			"Lsw15": {"pos": [[0, 4], [0, 5]], "init": 0},
			"Lsw17": {"pos": [[0, 6], [0, 7]], "init": 0},
		}

		self.BlockOccupancies = {
			"L31": [[1, 0]],
			"L31.E": [[1, 1]],
			BlockNameMap["LOSCAW"]: [[1, 2]],
			BlockNameMap["LOSCAM"]: [[1, 3]],
			BlockNameMap["LOSCAE"]: [[1, 4]],
			"D10.W": [[1, 5]],
			"D10": [[1, 6]],
			"S21.W": [[2, 0]],
			"S21": [[2, 1]],
			"S21.E": [[2, 2]],
			"N25.W": [[2, 3]],
			"N25": [[2, 4]],
			"N25.E": [[2, 5]],
		}

		self.TriggeredActions = {
			(1, 5, 1): [[self.address, 0, 4, 1], [self.address, 0, 5, 0]],
			(1, 6, 1): [[self.address, 0, 4, 0], [self.address, 0, 5, 1]],
			(1, 7, 1): [[self.address, 0, 6, 1], [self.address, 0, 7, 0]],
			(2, 0, 1): [[self.address, 0, 6, 0], [self.address, 0, 7, 1]],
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

		box = self.StopRelayBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.HandSwitchLockBox()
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

		box = self.BlockOccupancyBox(linemax=9)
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
