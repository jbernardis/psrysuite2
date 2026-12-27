import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class HydeJct(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["S16R", [[0, 0], [0, 1], [0, 2]]],
			["S18R", [[0, 3], [0, 4], [0, 5]]],
			["S16L", [[0, 7], [1, 0], [1, 1]]],
			["S20L", [[1, 4], [1, 5], [1, 6]]],
		]

		self.DwarfSignals = [
			["S20R", [[0, 6]]],
			["S18LB", [[1, 2]]],
			["S18LA", [[1, 3]]],
		]

		self.StopRelays = [
			["H20", [[2, 5]]],
			["H11", [[2, 7]]],
			["P42", [[2, 6]]],
		]

		self.SwitchControls = [
			["SSw15", [[1, 7], [2, 0]]],
			["SSw17", [[2, 1], [2, 2]]],
			["SSw19", [[2, 3], [2, 4]]],
		]

		self.SwitchPositions = {
			"SSw15": {"pos": [[0, 0], [0, 1]], "init": 0},
			"SSw17": {"pos": [[0, 2], [0, 3]], "init": 0},
			"SSw19": {"pos": [[0, 4], [0, 5]], "init": 0},
		}

		self.BlockOccupancies = {
			"H20": [[0, 6]],
			"H20.E": [[0, 7]],
			"P42.W": [[1, 0]],
			"P42": [[1, 1]],
			"P42.E": [[1, 2]],
			BlockNameMap["SOSHJW"]: [[1, 3]],
			BlockNameMap["SOSHJM"]: [[1, 4]],
			BlockNameMap["SOSHJE"]: [[1, 5]],
			"H11.W": [[1, 6]],
			"H11": [[1, 7]],
		}

		self.TriggeredActions = {
			(1, 7, 1): [[self.address, 0, 0, 1], [self.address, 0, 1, 0]],
			(2, 0, 1): [[self.address, 0, 0, 0], [self.address, 0, 1, 1]],
			(2, 1, 1): [[self.address, 0, 2, 1], [self.address, 0, 3, 0]],
			(2, 2, 1): [[self.address, 0, 2, 0], [self.address, 0, 3, 1]],
			(2, 3, 1): [[self.address, 0, 4, 1], [self.address, 0, 5, 0]],
			(2, 4, 1): [[self.address, 0, 4, 0], [self.address, 0, 5, 1]],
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

		box = self.StopRelayBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.SwitchControlBox()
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
