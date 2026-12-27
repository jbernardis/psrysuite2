import wx

from rrsim.nodedlg import NodeDlg, GREENMTN
from rrsim.blocknamemap import BlockNameMap


class Cliff(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SignalIndicators = [
			["C2", [[0, 0], [0, 1], [0, 2]]],
			["C4", [[0, 3], [0, 4], [0, 5]]],
			["C6", [[0, 6], [0, 6], [1, 0]]],
			["C8", [[1, 1], [1, 2], [1, 3]]],
			["C10", [[1, 4], [1, 5], [1, 6]]],
			["C12", [[1, 7], [2, 0], [2, 1]]],
			["C14", [[2, 2], [2, 3], [2, 4]]],
			["C18", [[2, 7], [3, 0], [3, 1]]],
			["C22", [[3, 2], [3, 3], [3, 4]]],
			["C24", [[3, 5], [3, 6], [3, 7]]],
		]

		self.HandSwitchIndicators = [
			["CSw3", [[4, 0]]],
			["!CSw3", [[4, 1]]],
			["CSw11", [[4, 2]]],
			["!CSw11", [[4, 3]]],
			["CSw15", [[4, 4]]],
			["!CSw15", [[4, 5]]],
			["CSw19", [[4, 6]]],
			["!CSw19", [[4, 7]]],
			["CSw21", [[5, 0]]],
			["!CSw21", [[5, 1]]],
		]

		self.OccupancyIndicators = [
			["B10", [[5, 2]]],
		]

		self.BreakerIndicators = [
			["Green Mountain", [[5, 3]]],
			["Sheffield", [[5, 4]]],
			["Cliveden", [[5, 5]]],
			["Reverser C22/C23", [[5, 6]]],
			["Bank", [[5, 7]]],
		]

		self.SwitchLocks = [
			["CSw31", [[6, 0]]],
			["CSw41", [[6, 1]]],
			["CSw43", [[6, 2]]],
			["CSw61", [[6, 3]]],
			["CSw9", [[6, 4]]],
			["CSw13", [[6, 5]]],
			["CSw17", [[6, 6]]],
			["CSw23", [[6, 7]]],
		]

		self.HandSwitchReversedIndicators = [
			["CSw21a", [[7, 0]]],
			["CSw21b", [[7, 1]]],
			["CSw19", [[7, 2]]],
			["CSw15", [[7, 3]]],
			["CSw11", [[7, 4]]],
		]

		self.Indicators = [
			["C Fleet", [[2, 5]]],
			["!C Fleet", [[2, 6]]],
		]

		self.RouteGroups = {
			"Sheffield East": {
				"C44E": {"pos": [0, 2], "init": 0},
				"C43E": {"pos": [0, 3], "init": 0},
				"C42E": {"pos": [0, 4], "init": 0},
				"C41E": {"pos": [0, 5], "init": 0},
				"C40E": {"pos": [0, 1], "init": 0},
				"C21E": {"pos": [0, 0], "init": 1},
			},
			"Sheffield West": {
				"C44W": {"pos": [1, 2], "init": 1},
				"C43W": {"pos": [1, 3], "init": 1},
				"C42W": {"pos": [0, 7], "init": 1},
				"C41W": {"pos": [0, 6], "init": 1},
				"C40W": {"pos": [1, 1], "init": 1},
				"C21W": {"pos": [1, 0], "init": 1},
			},
		}

		self.BlockOccupancies = {
			BlockNameMap["COSSHE"]: [[1, 4]],
			"C21": [[1, 5]],
			"C40": [[1, 6]],
			"C41": [[1, 7]],
			"C42": [[2, 0]],
			"C43": [[2, 1]],
			"C44": [[2, 2]],
			BlockNameMap["COSSHW"]: [[2, 3]],
		}

		self.SignalLevers = {
			"C2": [[2, 4], [2, 5], [2, 6]],
			"C4": [[2, 7], [3, 0], [3, 1]],
			"C6": [[3, 2], [3, 3], [3, 4]],
			"C8": [[3, 5], [3, 6], [3, 7]],
			"C10": [[4, 0], [4, 1], [4, 2]],
			"C12": [[4, 3], [4, 4], [4, 5]],
			"C14": [[4, 6], [4, 7], [7, 1]],
			"C18": [[5, 2], [5, 3], [5, 4]],
			"C22": [[5, 5], [5, 6], [5, 7]],
			"C24": [[6, 0], [6, 1], [6, 2]],

		}

		self.HandSwitchLevers = {
			"CSw3": [[6, 4]],
			"CSw11": [[6, 5]],
			"CSw15":  [[6, 6]],
			"CSw19": [[6, 7]],
			"CSw21": [[7, 0]],
		}

		self.Toggles = {
			"C Fleet": [[5, 1]],
			"C Release": [[6, 3]],
		}

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.OBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.SignalIndBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.HandSwitchIndicatorBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.OccupancyIndBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		box = self.BreakerIndBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.SwitchLockBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.HandSwitchRevIndBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
		vsz.AddSpacer(5)

		box = self.IBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.RouteSelectionBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.BlockOccupancyBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.SignalLeverBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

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
