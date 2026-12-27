import wx

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class GreenMountain(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.HighSignals = [
			["C2LB", [[0, 0], [0, 1], [0, 2]]],
			["C2R", [[0, 4], [0, 5], [0, 6]]],
			["C4RC", [[1, 6], [1, 7], [2, 0]]],
			["C4L", [[2, 2], [2, 3], [2, 4]]],
		]

		self.DwarfSignals = [
			["C2LD", [[0, 3]]],
			["C2LC", [[1, 1]]],
			["C4RD", [[2, 1]]],
		]

		self.SlowSignals = [
			["C2LA", [[0, 7], [1, 0]]],
			["C4RA", [[1, 3], [1, 3]]],
			["C4RB", [[1, 4], [1, 5]]],
		]

		self.HandSwitchLocks = [
			["CSw3", [[2, 5]]],
		]

		self.SwitchPositions = {
			"CSw3": {"pos": [[1, 0], [1, 1]], "init": 0}
		}

		self.BlockOccupancies = {
			"C11": [[1, 2]],
			BlockNameMap["COSGMW"]: [[1, 3]],
			"C10": [[1, 4]],
			"C30": [[1, 5]],
			"C31": [[1, 6]],
			BlockNameMap["COSGME"]: [[1, 7]],
			"C20": [[2, 0]],
		}

		self.RouteGroups = {
			"Green Mountain East": {
				"G12E": {"pos": [0, 3], "init": 0},
				"G10E": {"pos": [0, 2], "init": 0},
				"C10E": {"pos": [0, 1], "init": 1},
				"C30E": {"pos": [0, 0], "init": 0},
			},
			"Green Mountain West": {
				"G21W": {"pos": [0, 7], "init": 0},
				"C10W": {"pos": [0, 6], "init": 1},
				"C30W": {"pos": [0, 5], "init": 0},
				"C31W": {"pos": [0, 4], "init": 0},
			},
		}

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.OBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.SignalBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.HandSwitchLockBox()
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

		box = self.RouteSelectionBox()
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

		for rtgroup in self.RouteGroups.keys():
			index = 0
			lkeys = list(self.RouteGroups[rtgroup].keys())
			for i in range(len(lkeys)):
				rte = self.RouteGroups[rtgroup][lkeys[i]]
				if rte["init"] == 1:
					index = i
					break
			self.SendRouteSelectionValue(rtgroup, index)
