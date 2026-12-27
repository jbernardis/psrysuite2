import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class ParsonsJct(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["PA34LB", [[0, 0], [0, 1], [0, 2]]],
			["PA34LA", [[0, 4], [0, 5], [0, 6]]],
			["PA34RD", [[0, 7], [1, 0], [1, 1]]],
			["PA32RA", [[1, 3], [1, 4], [1, 5]]],
			["PA32RB", [[1, 7], [2, 0], [2, 1]]],
		]

		self.DwarfSignals = [
			["PA32L", [[0, 3]]],
			["PA34RC", [[1, 2]]],
			["PA34RB", [[1, 6]]],
			["PA34RA", [[2, 2]]],
		]
		self.StopRelays = [
			["P20", [[2, 3]]],
			["P30", [[2, 4]]],
			["P50", [[2, 5]]],
			["P11", [[2, 6]]],
		]

		self.SwitchPositions = {
			"PASw27": {"pos": [[0, 0], [0, 1]], "init": 0},
			"PASw29": {"pos": [[0, 2], [0, 3]], "init": 0},
			"PASw31": {"pos": [[0, 4], [0, 5]], "init": 0},
			"PASw33": {"pos": [[0, 6], [0, 7]], "init": 0},
			"PASw35": {"pos": [[1, 0], [1, 1]], "init": 0},
			"PASw37": {"pos": [[1, 2], [1, 3]], "init": 0},
		}

		self.BlockOccupancies = {
			"P20": [[1, 4]],
			"P20.E": [[1, 5]],
			"P30.W": [[1, 6]],
			"P30": [[1, 7]],
			"P30.E": [[2, 0]],
			BlockNameMap["POSPJ1"]: [[2, 1]],
			BlockNameMap["POSPJ2"]: [[2, 2]],
			"P50.W": [[2, 3]],
			"P50": [[2, 4]],
			"P50.E": [[2, 5]],
			"P11.W": [[2, 6]],
			"P11": [[2, 7]],
			"P11.E": [[3, 0]],
		}

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.OBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.SignalBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.StopRelayBox()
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
