import wx

from rrsim.nodedlg import NodeDlg
from rrsim.rrwidget import SwitchControl, SwitchPosition, HighSignal, DwarfSignal, OccupancyIndicator, StopRelay,\
	BlockOccupancy, Breaker


class Latham(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["L4R", [[1, 2], [1, 3], [1, 4]]],
			["L6RA", [[1, 6], [1, 7], [2, 0]]],
			["L6L", [[2, 5], [2, 6], [2, 7]]],
			["L8L", [[3, 0], [3, 1], [3, 2]]],
		]

		self.DwarfSignals = [
			["L6RB", [[1, 5]]],
			["L8R", [[2, 1]]],
			["L4L", [[2, 4]]],
		]

		self.SwitchControls = [
			["LSw1", [[0, 0], [0, 1]]],
			["LSw3", [[2, 2], [0, 3]]],
			["LSw5", [[0, 4], [0, 5]]],
			["LSw7", [[0, 7], [0, 6]]],
			["LSw9", [[1, 0], [1, 1]]],
		]

		self.OccupancyIndicators = [
			["L10", [[3, 3]]],
			["L31", [[3, 4]]],
			["P11", [[3, 5]]],
		]

		self.StopRelays = [
			["L20", [[3, 6]]],
			["P21", [[3, 7]]],
			["L11", [[4, 0]]],
			["L21", [[4, 1]]],
		]

		self.SwitchPositions = {
			"Lsw1": {"pos": [[0, 0], [0, 1]], "init": 0},
			"Lsw3": {"pos": [[0, 2], [0, 3]], "init": 0},
			"Lsw5": {"pos": [[0, 4], [0, 5]], "init": 0},
			"Lsw7": {"pos": [[0, 6], [0, 7]], "init": 0},
			"Lsw9": {"pos": [[1, 0], [1, 1]], "init": 0},
		}

		self.BlockOccupancies = {
			"L11.W": [[2, 1]],
			"L11": [[2, 2]],
			"L20": [[1, 2]],
			"L20.E": [[1, 3]],
			"L21.W": [[2, 3]],
			"L21": [[2, 4]],
			"L21.E": [[2, 5]],
			"P21": [[1, 4]],
			"P21.E": [[1, 5]],
			"Latham OS W": [[1, 6]],
			"Latham OS M": [[1, 7]],
			"Latham OS E": [[2, 0]],
		}

		self.Breakers = {
			"Cliveden": [[2, 6]],
			"Latham": [[2, 7]],
			"Cornell": [[3, 0]],
			"Parsons": [[3, 1]],
			"South Jct": [[3, 2]],
			"Circus Jct": [[3, 3]],
			"Southport": [[3, 4]],
			"Lavin Yd": [[3, 5]],
			"Rev P31": [[3, 6]],
			"Rev P41": [[3, 7]],
			"Rev P50": [[4, 0]],
			"Rev C22/C23": [[4, 1]],
		}

		self.TriggeredActions = {
			(0, 0, 1): [[self.address, 0, 0, 1], [self.address, 0, 1, 0]],
			(0, 1, 1): [[self.address, 0, 0, 0], [self.address, 0, 1, 1]],
			(2, 2, 1): [[self.address, 0, 2, 1], [self.address, 0, 3, 0]],
			(0, 3, 1): [[self.address, 0, 2, 0], [self.address, 0, 3, 1]],
			(0, 4, 1): [[self.address, 0, 4, 1], [self.address, 0, 5, 0]],
			(0, 5, 1): [[self.address, 0, 4, 0], [self.address, 0, 5, 1]],
			(0, 7, 1): [[self.address, 0, 6, 1], [self.address, 0, 7, 0]],
			(0, 6, 1): [[self.address, 0, 6, 0], [self.address, 0, 7, 1]],
			(1, 0, 1): [[self.address, 1, 0, 1], [self.address, 1, 1, 0]],
			(1, 1, 1): [[self.address, 1, 0, 0], [self.address, 1, 1, 1]],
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

		box = wx.StaticBox(self, wx.ID_ANY, "Breakers")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name in self.Breakers:
			hs = Breaker(box, self, name, self.images)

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
			
		for brkname in self.Breakers.keys():
			self.SendBreakerValue(brkname, 1)
