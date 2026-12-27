import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class PortB(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["PB2R", [[0, 0], [0, 1], [0, 2]]],
			["PB4R", [[0, 3], [0, 4], [0, 5]]],
			["PB2L", [[0, 6], [0, 7], [1, 0]]],
			["PB4L", [[1, 1], [1, 2], [1, 3]]],
			["PB12L", [[1, 4], [1, 5], [1, 6]]],
			["PB14L", [[1, 7], [2, 0], [2, 1]]],
			["PB12R", [[2, 2], [2, 3], [2, 4]]],
			["PB14R", [[2, 5], [2, 6], [2, 7]]],
		]

		self.SignalIndicators = [
			["PB2", [[3, 0], [3, 1], [3, 2]]],
			["PB4", [[3, 3], [3, 4], [3, 5]]],
			["PB12", [[4, 0], [4, 1], [4, 2]]],
			["PB14", [[4, 3], [4, 4], [4, 5]]],
		]

		self.HandSwitchIndicators = [
			["PBSw5", [[3, 6]]],
			["!PBSw5", [[3, 7]]],
			["PBSw15", [[4, 6]]],
			["!PBSw15", [[4, 7]]],
		]

		self.OccupancyIndicators = [
			["P30", [[5, 0]]],
			["P42", [[5, 1]]],
		]

		self.BreakerIndicators = [
			["South Jct", [[5, 4]]],
			["Circus Jct", [[5, 5]]],
		]

		self.HandSwitchLocks = [
			["PBSw5", [[6, 0]]],
			["PBSw15", [[6, 3]]],
		]

		self.SwitchLocks = [
			["PBSw1", [[5, 6]]],
			["PBSw3", [[5, 7]]],
			["PBSw11", [[6, 1]]],
			["PBSw13", [[6, 2]]],
		]

		self.StopRelays = [
			["P32", [[6, 4]]],
			["P41", [[6, 5]]],
		]

		self.Indicators = [
			["Shore Signal", [[5, 2]]],
			["Hyde Jct Sig", [[5, 3]]],
			["PBX0", [[6, 6]]],
		]

		self.SwitchPositions = {
			"PBSw1": {"pos": [[0, 0], [0, 1]], "init": 0},
			"PBSw3": {"pos": [[0, 2], [0, 3]], "init": 0},
			"PBSw11": {"pos": [[0, 4], [0, 5]], "init": 0},
			"PBSw13": {"pos": [[0, 6], [0, 7]], "init": 0},
			"PBSw5": {"pos": [[1, 0], [1, 1]], "init": 0},
			"PBSw15A": {"pos": [[1, 2], [1, 3]], "init": 0},
			"PBSw15B": {"pos": [[1, 4], [1, 5]], "init": 0},
			"PBSw17": {"pos": [[5, 4], [5, 5]], "init": 0},
		}

		self.BlockOccupancies = {
			"P40": [[1, 6]],
			"P40.E": [[1, 7]],
			BlockNameMap["POSSJ1"]: [[2, 1]],
			BlockNameMap["POSSJ2"]: [[2, 0]],
			"P31.W": [[2, 2]],
			"P31": [[2, 3]],
			"P31.E": [[2, 4]],
			"P32.W": [[2, 5]],
			"P32": [[2, 6]],
			"P32.E": [[2, 7]],
			BlockNameMap["POSCJ1"]: [[3, 1]],
			BlockNameMap["POSCJ2"]: [[3, 0]],
			"P41.W": [[3, 2]],
			"P41": [[3, 3]],
			"P41.E": [[3, 4]],
			"P33": [[5, 6]],
		}

		self.SignalLevers = {
			"PB2": [[3, 5], [3, 6], [3, 7]],
			"PB4": [[4, 0], [4, 1], [4, 2]],
			"PB12": [[4, 4], [4, 5], [4, 6]],
			"PB14": [[4, 7], [5, 0], [5, 1]],
		}

		self.HandSwitchLevers = {
			"PBSw5": [[4, 3]],
			"PBSw15":  [[5, 2]],
		}

		self.Toggles = {
			"PB Release": [[5, 3]],
		}

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.OBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.SignalBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.SignalIndBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.StopRelayBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.SwitchLockBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		box = self.HandSwitchLockBox()
		hsz.Add(box)

		vsz.Add(hsz)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.HandSwitchIndicatorBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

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

		box = self.BlockOccupancyBox(linemax=9)
		vsz.Add(box)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.SignalLeverBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.HandSwitchLeverBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.ToggleBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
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
