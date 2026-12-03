import wx

from rrsim.nodedlg import NodeDlg
from rrsim.rrwidget import SwitchControl, SwitchPosition, HighSignal, DwarfSignal, OccupancyIndicator, StopRelay,\
	BlockOccupancy, Indicator


class Dell(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["D4RA", [[0, 0], [0, 1], [0, 2]]],
			["D4RB", [[0, 3], [0, 4], [0, 5]]],
			["D4L", [[1, 0], [1, 1], [1, 2]]],
			["D6L", [[1, 3], [1, 4], [1, 5]]],
		]

		self.DwarfSignals = [
			["D6RA", [[1, 6]]],
			["D6RB", [[1, 7]]],
		]

		self.Indicators = [
			["LAPX", [[1, 6]]],
		]

		self.SwitchControls = [
			["DSw1", [[2, 3], [2, 4]]],
			["DSw3", [[2, 5], [2, 6]]],
			["DSw7", [[3, 1], [3, 2]]],
			["DSw11", [[3, 3], [3, 4]]],
		]

		self.OccupancyIndicators = [
			["H13", [[1, 7]]],
			["D10", [[2, 0]]],
			["S20", [[2, 1]]],
		]

		self.HandSwitchLocks = [
			["DSw9", [[2, 2]]],
		]

		self.StopRelays = [
			["D20", [[3, 5]]],
			["H23", [[3, 6]]],
			["D11", [[3, 7]]],
		]

		self.SwitchPositions = {
			"Dsw1": {"pos": [[0, 0], [0, 1]], "init": 0},
			"Dsw3": {"pos": [[0, 2], [0, 3]], "init": 0},
			"Dsw7": {"pos": [[0, 6], [0, 7]], "init": 0},
			"Dsw9": {"pos": [[1, 0], [1, 1]], "init": 0},
			"Dsw11": {"pos": [[1, 2], [1, 3]], "init": 0},
		}

		self.BlockOccupancies = {
			"D20": [[1, 4]],
			"D20.E": [[1, 5]],
			"H23": [[1, 6]],
			"H23.E": [[1, 7]],
			"Valley Jct OS W": [[2, 0]],
			"Valley Jct OS E": [[2, 1]],
			"D11.W": [[2, 2]],
			"D11A": [[2, 3]],
			"D11B": [[2, 4]],
			"D11.E": [[2, 5]],
		}

		self.TriggeredActions = {
			(2, 3, 1): [[self.address, 0, 0, 1], [self.address, 0, 1, 0]],
			(2, 4, 1): [[self.address, 0, 0, 0], [self.address, 0, 1, 1]],
			(2, 5, 1): [[self.address, 0, 2, 1], [self.address, 0, 3, 0]],
			(2, 6, 1): [[self.address, 0, 2, 0], [self.address, 0, 3, 1]],
			(3, 1, 1): [[self.address, 0, 6, 1], [self.address, 0, 7, 0]],
			(3, 2, 1): [[self.address, 0, 6, 0], [self.address, 0, 7, 1]],
			(3, 3, 1): [[self.address, 1, 2, 1], [self.address, 1, 3, 0]],
			(3, 4, 1): [[self.address, 1, 2, 0], [self.address, 1, 3, 1]],
		}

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

		box = wx.StaticBox(self, wx.ID_ANY, "Turnout Controls")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.SwitchControls:
			hs = SwitchControl(box, name, self.images)
			for bx in range(2):
				self.widgetMap[tuple(bits[bx])] = [hs, bx]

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

		box = wx.StaticBox(self, wx.ID_ANY, "Stop Relays")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.StopRelays:
			hs = StopRelay(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)

		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Indicators")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		for name, bits in self.Indicators:
			sl = Indicator(box, name, images)
			self.widgetMap[tuple(bits[0])] = [sl, 0]
			hsz.Add(sl)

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
