import wx

from rrsim.nodedlg import NodeDlg
from rrsim.rrwidget import HighSignal, DwarfSignal, SignalIndicator, BreakerIndicator, SwitchLock, OccupancyIndicator, \
	SwitchPosition, BlockOccupancy, RouteSelection, SignalLever, Toggle


class Yard(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.HighSignals = [
			["Y34L", [[3, 1], [3, 2], [3, 3]]]
		]
		self.DwarfSignals = [
			["Y34RA", [[2, 7]]],
			["Y34RB", [[3, 0]]],
		]
		self.SignalIndicators = [
			["Y2", [[0, 0], [0, 1], [0, 2]]],
			["Y4", [[0, 3], [0, 4], [0, 5]]],
			["Y8", [[0, 6], [0, 7], [1, 0]]],
			["Y10", [[1, 1], [1, 2], [1, 3]]],
			["Y22", [[1, 4], [1, 5], [1, 6]]],
			["Y24", [[1, 7], [2, 0], None]],
			["Y26", [[2, 1], [2, 2], [2, 3]]],
			["Y34", [[2, 4], [2, 5], [2, 6]]],
		]
		self.BreakerIndicators = [
			["Kale", [[3, 4]]],
			["East End Jct", [[3, 5]]],
			["Cornell Jct", [[3, 6]]],
			["Engine Yard", [[3, 7]]],
			["Waterman", [[4, 0]]],

		]
		self.SwitchLocks = [
			["YSw1", [[4, 3]]],
			["YSw3", [[4, 4]]],
			["YSw7", [[4, 5]]],
			["YSw9", [[4, 6]]],
			["YSw17", [[4, 7]]],
			["YSw19", [[5, 0]]],
			["YSw21", [[5, 1]]],
			["YSw23", [[5, 2]]],
			["YSw25", [[5, 3]]],
			["YSw29", [[5, 4]]],
			["YSw33", [[5, 5]]],
		]

		self.OccupancyIndicators = [
			["L20", [[4, 1]]],
			["P50", [[4, 2]]],
		]

		self.SwitchPositions = {
			"YSw33": {"pos": [[0, 0], [0, 1]], "init": 0}
		}

		self.BlockOccupancies = {
			"Y70": [[4, 3]],
			"Y81": [[5, 3]],
			"Y82": [[4, 6]],
			"Y83": [[4, 7]],
			"Y84": [[5, 0]],
			"Y87": [[5, 2]],
			"WY OS E": [[4, 4]],
			"WY OS W": [[5, 1]],
		}

		self.RouteGroups = {
			"Waterman East": {
				"Y81 East": {"pos": [3, 3], "init": 1},
				"Y82 East": {"pos": [3, 4], "init": 0},
				"Y83 East": {"pos": [3, 5], "init": 0},
				"Y84 East": {"pos": [3, 6], "init": 0},
			},
			"Waterman West": {
				"Y81 West": {"pos": [3, 7], "init": 1},
				"Y82 West": {"pos": [4, 0], "init": 0},
				"Y83 West": {"pos": [4, 1], "init": 0},
				"Y84 West": {"pos": [4, 2], "init": 0},
			},
		}

		self.SignalLevers = {
			"Y2": [[0, 2], [0, 3], [0, 4]],
			"Y4": [[0, 5], [0, 6], [0, 7]],
			"Y8": [[1, 0], [1, 1], [1, 2]],
			"Y10": [[1, 3], [1, 4], [1, 5]],
			"Y22": [[1, 6], [1, 7], [2, 0]],
			"Y24": [None, [2, 1], [2, 2]],
			"Y26": [[2, 3], [2, 4], [2, 5]],
			"Y34": [[2, 6], [2, 7], [3, 0]],
		}

		self.Toggles = {
			"Release": [[3, 1]],
			"WOS1NORM": [[3, 2]],
		}
		self.widgetMap = {}

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		signals = {}

		box = wx.StaticBox(self, wx.ID_ANY, "Signals")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		for name, bits in self.HighSignals:
			hs = HighSignal(box, name, self.images)
			for bx in range(3):
				self.widgetMap[tuple(bits[bx])] = [hs, bx]

			signals[name] = hs

		for name, bits in self.DwarfSignals:
			hs = DwarfSignal(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			signals[name] = hs

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		for n in sorted(signals.keys()):
			hsz.Add(signals[n])
		bsizer.Add(hsz)
		box.SetSizer(bsizer)

		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Signal Indicators")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.SignalIndicators:
			hs = SignalIndicator(box, name, self.images)
			for bx in range(3):
				if bits[bx] is not None:
					self.widgetMap[tuple(bits[bx])] = [hs, bx]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)

		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Breaker Indicators")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.BreakerIndicators:
			hs = BreakerIndicator(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)

		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Occupancy Indicators")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.OccupancyIndicators:
			hs = OccupancyIndicator(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)

		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Turnout Locks")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.SwitchLocks:
			hs = SwitchLock(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)

		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Turnout Positions")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name in self.SwitchPositions.keys():
			hs = SwitchPosition(box, self, name, self.images, self.SwitchPositions[name]["init"])
			bits = self.SwitchPositions[name]["pos"]
			for bx in range(len(bits)):
				if bits[bx] is not None:
					self.actionsMap[tuple(bits[bx])] = [hs, bx]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)

		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Block Occupancy")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name in self.BlockOccupancies.keys():
			hs = BlockOccupancy(box, self, name, self.images)

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)

		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Route Selection")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for group, grpinfo in self.RouteGroups.items():
			names = list(grpinfo.keys())
			init = 0
			for grp in grpinfo.values():
				if grp.get("init") == 1:
					break
				init += 1
			else:
				init = 0

			bits = []
			for grp in grpinfo.values():
				bits.append(grp["pos"])

			rs = RouteSelection(box, self, group, names, bits, images, init)
			hsz.Add(rs)

			for name in grpinfo:
				bits = grpinfo[name]["pos"]
				self.actionsMap[tuple(bits)] = [rs, 0]

		bsizer.Add(hsz)
		box.SetSizer(bsizer)

		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Signal Levers")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		for slnm in self.SignalLevers.keys():
			bits = self.SignalLevers[slnm]
			disabled = []
			for bx in range(len(bits)):
				if bits[bx] is None:
					disabled.append(bx)
			sl = SignalLever(box, self, slnm, images, disabled)
			hsz.Add(sl)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)

		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Miscellaneous")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		for slnm in self.Toggles.keys():
			sl = Toggle(box, self, slnm, images)
			hsz.Add(sl)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)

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
