import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class Cornell(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.HighSignals = [
			["Y4L", [[0, 0], [0, 1], [0, 2]]],
			["Y2R", [[0, 4], [0, 5], [0, 6]]],
			["Y4RA", [[0, 7], [1, 0], [1, 1]]],
		]
		self.DwarfSignals = [
			["Y2L", [[0, 3]]],
			["Y4RB", [[1, 2]]],
		]

		self.StopRelays = [
			["Y21", [[1, 3]]],
			["L10", [[1, 4]]],
		]

		self.SwitchPositions = {
			"YSw1": {"pos": [[0, 0], [0, 1]], "init": 0},
			"YSw3": {"pos": [[0, 2], [0, 3]], "init": 0},
		}

		self.BlockOccupancies = {
			"Y21.W": [[0, 4]],
			"Y21": [[0, 5]],
			"Y21.E": [[0, 6]],
			BlockNameMap["YOSCJW"]: [[0, 7]],
			BlockNameMap["YOSCJE"]: [[1, 0]],
			"L10.W": [[1, 1]],
			"L10": [[1, 2]],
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
