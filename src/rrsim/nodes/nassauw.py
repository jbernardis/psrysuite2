import wx
import logging

from rrsim.nodedlg import NodeDlg, KRULISH
from rrsim.blocknamemap import BlockNameMap


class NassauW(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["N11W", [[2, 1], [2, 2], [2, 3]]],
			["N21W", [[2, 4], [2, 5], [2, 6]]],
		]

		self.DwarfSignals = [
			["N14LC", [[0, 0]]],
			["N14LB", [[0, 1]]],
			["N20R", [[0, 2]]],
			["N20L", [[0, 3]]],
			["N18R", [[2, 0]]],
			["N14LD", [[7, 4]]],
			["N24RD", [[7, 5]]],
			["S11 Appr", [[2, 7]]],
			["RH Appr", [[3, 0]]],
			["Bank Appr", [[3, 1]]],
		]

		self.SlowSignals = [
			["N14LA", [[0, 4], [0, 5]]],
			["N16L", [[0, 6], [0, 7]]],
			["N18LB", [[1, 0], [1, 1]]],
			["N18LA", [[1, 2], [1, 3]]],
			["N16R", [[1, 4], [1, 5]]],
			["N14R", [[1, 6], [1, 3]]],
		]

		self.Indicators = [
			["N Fleet", [[3, 2]]],
			["!N Fleet", [[3, 3]]],
		]

		self.SignalIndicators = [
			["N14", [[3, 4], [3, 5], [3, 6]]],
			["N16", [[3, 7], [4, 0], [4, 1]]],
			["N18", [[4, 2], [4, 3], [4, 4]]],
			["N20", [[4, 5], [4, 6], [4, 7]]],
		]

		self.BreakerIndicators = [
			["Krulish", [[6, 0]]],
			["Nassau West", [[6, 1]]],
			["Nassau East", [[6, 2]]],
			["Southport Jct", [[6, 3]]],
			["Wilson City Yd", [[6, 4]]],
			["Thomas Yd", [[6, 5]]],
		]

		self.SwitchControls = [
			["KSw1", [[5, 0], [5, 1]]],
			["KSw3", [[5, 2], [5, 3]]],
			["KSw5", [[5, 4], [5, 5]]],
			["KSw7", [[5, 6], [5, 7]]],
		]

		self.SwitchLocks = [
			["Nassau West 0", [[6, 6]]],
			["Nassau West 1", [[6, 7]]],
			["Nassau West 2", [[7, 0]]],
			["Nassau West 3", [[7, 1]]],
		]

		self.SwitchPositions = {
			"NSw19": {"pos": [[0, 0], [0, 1]], "init": 0},
			"NSw21": {"pos": [[0, 2], [0, 3]], "init": 0},
			"NSw23": {"pos": [[0, 4], [0, 5]], "init": 0},
			"NSw25": {"pos": [[0, 6], [0, 7]], "init": 0},

			"NSw27": {"pos": [[1, 0], [1, 1]], "init": 0},
			"NSw29": {"pos": [[1, 2], [1, 3]], "init": 0},
			"NSw31": {"pos": [[1, 4], [1, 5]], "init": 0},
			"NSw33": {"pos": [[1, 6], [1, 7]], "init": 0},
			"NSw35": {"pos": [[7, 5], [7, 6]], "init": 0},
		}

		self.BlockOccupancies = {
			"N21.W": [[2, 0]],
			"N21": [[2, 1]],
			"N21.E": [[2, 2]],
			BlockNameMap["NWOSTY"]: [[2, 3]],
			BlockNameMap["NWOSCY"]: [[2, 4]],
			BlockNameMap["NWOSW"]: [[2, 5]],
			BlockNameMap["NWOSE"]: [[2, 6]],
			"N32": [[2, 7]],
			"N31": [[3, 0]],
			"N12": [[3, 1]],
		}

		self.Breakers = {
			"Krulish Yd": [[6, 1]],
			"Thomas Yd": [[6, 2]],
			"Wilson City": [[6, 3]],
			"Krulish": [[6, 4]],
			"Nassau W": [[6, 5]],
			"Nassau E": [[6, 6]],
			"Foss": [[6, 7]],
			"Dell": [[7, 0]],
		}

		self.RouteGroups = {
			"Coach Yard Track": {
				"A": {"pos": [7, 1], "init": 1},
				"B": {"pos": [7, 2], "init": 0},
				"C": {"pos": [7, 3], "init": 0},
				"D": {"pos": [7, 4], "init": 0},
			},
		}

		self.SignalLevers = {
			"N14": [[3, 4], [3, 5], [3, 6]],
			"N16": [[3, 7], [4, 0], [4, 1]],
			"N18": [[4, 2], [4, 3], [4, 4]],
			"N20": [[4, 5], [4, 6], [4, 7]],
			"N24": [[5, 0], [5, 1], [5, 2]],
			"N26": [[5, 3], [5, 4], [5, 5]],
			"N28": [[5, 6], [5, 7], [6, 0]],
		}

		self.Toggles = {
			"N Release": [[3, 2]],
			"N Fleet": [[3, 3]],
		}

		self.TriggeredActions = {
			(5, 0, 1): [[KRULISH, 0, 0, 1], [KRULISH, 0, 1, 0]],
			(5, 1, 1): [[KRULISH, 0, 0, 0], [KRULISH, 0, 1, 1]],
			(5, 2, 1): [[KRULISH, 0, 2, 1], [KRULISH, 0, 3, 0]],
			(5, 3, 1): [[KRULISH, 0, 2, 0], [KRULISH, 0, 3, 1]],
			(5, 4, 1): [[KRULISH, 0, 4, 1], [KRULISH, 0, 5, 0]],
			(5, 5, 1): [[KRULISH, 0, 4, 0], [KRULISH, 0, 5, 1]],
			(5, 6, 1): [[KRULISH, 0, 6, 1], [KRULISH, 0, 7, 0]],
			(5, 7, 1): [[KRULISH, 0, 6, 0], [KRULISH, 0, 7, 1]],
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

		box = self.SignalIndBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		box = self.SwitchControlBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.BreakerIndBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.IndicatorBox(lbl="Other Indicators")
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.SwitchLockBox()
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

		box = self.BreakerBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.RouteSelectionBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.SignalLeverBox()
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

	def UpdateSwitchPosition(self, swname, direction):
		bx = 1 if direction == 'R' else 0
		try:
			pos = self.SwitchPositions[swname]["pos"]
		except KeyError:
			logging.error("Unable to determine switch from name: %s" % swname)
			return

		widget, _ = self.actionsMap[tuple(pos[0])]
		widget.PerformAction(0, 0, bx, 1)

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

		for brkname in self.Breakers.keys():
			self.SendBreakerValue(brkname, 1)
