import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class Shore(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["S4R", [[0, 0], [0, 1], [0, 2]]],
			["S12R", [[0, 3], [0, 4], [0, 5]]],
			["S4LB", [[0, 7], [1, 0], [1, 1]]],
			["S4LC", [[1, 2], [1, 3], [1, 4]]],
			["S12LA", [[1, 5], [1, 6], [1, 7]]],
			["S12LC", [[2, 1], [2, 2], [2, 3]]],
		]

		self.DwarfSignals = [
			["S4LA", [[0, 6]]],
			["S12LB", [[2, 0]]],
			["F10H", [[2, 4]]],
			["F10D", [[2, 5]]],
			["S8R", [[2, 6]]],
			["S8L", [[2, 7]]],
		]

		self.BreakerIndicators = [
			["Shore", [[3, 6]]],
			["Harper's Ferry", [[3, 7]]],
		]

		self.OccupancyIndicators = [
			["S10", [[3, 2]]],
			["H20", [[3, 3]]],
			["S21", [[3, 4]]],
			["P32", [[3, 5]]],
		]

		self.SwitchControls = [
			["SSw3", [[4, 1], [4, 2]]],
			["SSw5", [[4, 3], [4, 4]]],
			["SSw7", [[4, 5], [4, 6]]],
			["SSw9", [[4, 7], [5, 0]]],
			["SSw11", [[5, 1], [5, 2]]],
			["SSw13", [[5, 3], [5, 4]]],
		]

		self.HandSwitchLocks = [
			["SSw1", [[4, 0]]],
			["CSw15", [[6, 4]]],
		]

		self.StopRelays = [
			["S20", [[5, 6]]],
			["S11", [[5, 7]]],
			["H30", [[6, 0]]],
			["H10", [[6, 1]]],
			["F10", [[6, 2]]],
			["F11", [[6, 3]]],
		]

		self.Indicators = [
			["SXG", [[6, 5]]],
			["BX", [[5, 5]]],
		]

		self.SwitchPositions = {
			"SSw1": {"pos": [[0, 0], [0, 1]], "init": 0},
			"SSw3": {"pos": [[0, 2], [0, 3]], "init": 0},
			"SSw5": {"pos": [[0, 4], [0, 5]], "init": 0},
			"SSw7": {"pos": [[0, 6], [0, 7]], "init": 0},
			"SSw9": {"pos": [[1, 0], [1, 1]], "init": 0},
			"SSw11": {"pos": [[1, 2], [1, 3]], "init": 0},
			"SSw13": {"pos": [[1, 4], [1, 5]], "init": 0},
			"CSw15": {"pos": [[4, 2], [4, 3]], "init": 0},
		}

		self.BlockOccupancies = {
			"S20.W": [[1, 6]],
			"S20A": [[1, 7]],
			"S20B": [[2, 1]],
			"S20C": [[2, 0]],
			"S20.E": [[2, 2]],
			BlockNameMap["SOSW"]: [[2, 3]],
			BlockNameMap["SOSE"]: [[2, 4]],
			"S11.W": [[2, 5]],
			"S11A": [[4, 4]],
			"S11B": [[2, 6]],
			"S11.E": [[2, 7]],
			"H30.W": [[3, 0]],
			"H30A": [[4, 5]],
			"H30B": [[3, 1]],
			"H10.W": [[3, 2]],
			"H10A": [[4, 6]],
			"H10B": [[3, 3]],
			"F10": [[3, 4]],
			"F10.E": [[3, 5]],
			BlockNameMap["SOSHF"]: [[3, 6]],
			"F11.W": [[3, 7]],
			"F11": [[4, 0]],
		}

		self.TriggeredActions = {
			(4, 1, 1): [[self.address, 0, 2, 1], [self.address, 0, 3, 0]],
			(4, 2, 1): [[self.address, 0, 2, 0], [self.address, 0, 3, 1]],
			(4, 3, 1): [[self.address, 0, 4, 1], [self.address, 0, 5, 0]],
			(4, 4, 1): [[self.address, 0, 4, 0], [self.address, 0, 5, 1]],
			(4, 5, 1): [[self.address, 0, 6, 1], [self.address, 0, 7, 0]],
			(4, 6, 1): [[self.address, 0, 6, 0], [self.address, 0, 7, 1]],
			(4, 7, 1): [[self.address, 1, 0, 1], [self.address, 1, 1, 0]],
			(5, 0, 1): [[self.address, 1, 0, 0], [self.address, 1, 1, 1]],
			(5, 1, 1): [[self.address, 1, 2, 1], [self.address, 1, 3, 0]],
			(5, 2, 1): [[self.address, 1, 2, 0], [self.address, 1, 3, 1]],
			(5, 3, 1): [[self.address, 1, 4, 1], [self.address, 1, 5, 0]],
			(5, 4, 1): [[self.address, 1, 4, 0], [self.address, 1, 5, 1]],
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

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.BreakerIndBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.OccupancyIndBox()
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

		box = self.BlockOccupancyBox(linemax=11)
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
