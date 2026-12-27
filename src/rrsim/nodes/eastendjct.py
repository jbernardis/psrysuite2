import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class EastEndJct(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.HighSignals = [
			["Y10L", [[0, 0], [0, 1], [0, 2]]],
			["Y8R", [[0, 6], [0, 7], [1, 0]]],
		]
		self.DwarfSignals = [
			["Y8LA", [[0, 3]]],
			["Y8LB", [[0, 4]]],
			["Y8LC", [[0, 5]]],
			["Y10R", [[1, 1]]],
		]

		self.StopRelays = [
			["Y11", [[1, 3]]],
			["Y20", [[1, 2]]],
		]

		self.SwitchPositions = {
			"YSw7": {"pos": [[0, 0], [0, 1]], "init": 0},
			"YSw9": {"pos": [[0, 2], [0, 3]], "init": 0},
			"YSw11": {"pos": [[0, 4], [0, 5]], "init": 0},
		}

		self.BlockOccupancies = {
			"Y11": [[1, 3]],
			"Y11.W": [[1, 2]],
			"Y20": [[0, 6]],
			"Y20.E": [[0, 7]],
			BlockNameMap["YOSEJW"]: [[1, 0]],
			BlockNameMap["YOSEJE"]: [[1, 1]],
		}
		self.widgetMap = {}

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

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
