import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class Krulish(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["K8R", [[0, 0], [0, 1], [0, 2]]],
			["K4R", [[0, 3], [0, 4], [0, 5]]],
			["K2R", [[0, 6], [0, 7], [1, 0]]],
			["K2L", [[1, 1], [1, 2], [1, 3]]],
			["K8LB", [[1, 5], [1, 6], [1, 7]]],
		]

		self.DwarfSignals = [
			["K8LA", [[1, 4]]],
		]

		self.StopRelays = [
			["N10", [[2, 5]]],
			["N11", [[2, 7]]],
			["N20", [[2, 6]]],
		]

		self.BreakerIndicators = [
			["Krulish Yd", [[2, 4]]],
		]

		self.SwitchPositions = {
			"KSw1": {"pos": [[0, 0], [0, 1]], "init": 0},
			"KSw3": {"pos": [[0, 2], [0, 3]], "init": 0},
			"KSw5": {"pos": [[0, 4], [0, 5]], "init": 0},
			"KSw7": {"pos": [[0, 6], [0, 7]], "init": 0},
		}

		self.BlockOccupancies = {
			"N10.W": [[1, 2]],
			"N10": [[1, 3]],
			"N10.E": [[1, 4]],
			"N11.W": [[2, 3]],
			"N11": [[2, 4]],
			"N11.E": [[2, 5]],
			"N20.W": [[1, 5]],
			"N20": [[1, 6]],
			"N20.E": [[1, 7]],
			BlockNameMap["KOSW"]: [[2, 0]],
			BlockNameMap["KOSM"]: [[2, 1]],
			BlockNameMap["KOSE"]: [[2, 2]],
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

		box = self.BreakerIndBox()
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
