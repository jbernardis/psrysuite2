import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class Kale(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.DwarfSignals = [
			["Y20D", [[0, 7]]],
			["Y20H", [[0, 6]]],
			["Y22L", [[0, 0]]],
			["Y24LA", [[0, 4]]],
			["Y24LB", [[0, 5]]],
			["Y26LA", [[0, 1]]],
			["Y26LB", [[0, 2]]],
			["Y26LC", [[0, 3]]],
			["Y26R", [[1, 0]]],
		]

		self.SlowSignals = [
			["Y22R", [[1, 1], [1, 2]]],
		]

		self.SwitchPositions = {
			"YSw17": {"pos": [[0, 0], [0, 1]], "init": 0},
			"YSw19": {"pos": [[0, 2], [0, 3]], "init": 0},
			"YSw21": {"pos": [[0, 4], [0, 5]], "init": 0},
			"YSw23": {"pos": [[0, 6], [0, 7]], "init": 0},
			"YSw25": {"pos": [[1, 0], [1, 1]], "init": 0},
			"YSw27": {"pos": [[1, 2], [1, 3]], "init": 0},
			"YSw29": {"pos": [[1, 4], [1, 5]], "init": 0},
		}

		self.BlockOccupancies = {
			"Y10": [[2, 7]],
			"Y30": [[1, 6]],
			"Y50": [[2, 3]],
			"Y51": [[2, 2]],
			"Y52": [[2, 1]],
			"Y53": [[2, 0]],
			BlockNameMap["YOSKL1"]: [[2, 5]],
			BlockNameMap["YOSKL2"]: [[2, 4]],
			BlockNameMap["YOSKL3"]: [[2, 6]],
			BlockNameMap["YOSKL4"]: [[1, 7]],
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
