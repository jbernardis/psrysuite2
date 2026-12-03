import wx

from rrsim.nodedlg import NodeDlg
from rrsim.rrwidget import DwarfSignal, HighSignal, StopRelay, SwitchPosition, BlockOccupancy


class Cornell(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.HighSignals = [
			["Y4L", [[0, 0], [0, 1], [0, 2]]],
			["Y2R", [[0, 4], [0, 5], [0, 6]]],
			["Y4RA", [[0, 7], [1, 0], [1, 1]]],
		]
		self.DwarfSignals = [
			["Y2L", [[0, 3]]],
			["Y4RB", [[1, 2]]],
		]

		self.StopRelays = [
			["Y21", [[1, 3]]],
			["L10", [[1, 4]]],
		]

		self.SwitchPositions = {
			"YSw1": {"pos": [[0, 0], [0, 1]], "init": 0},
			"YSw3": {"pos": [[0, 2], [0, 3]], "init": 0},
		}

		self.BlockOccupancies = {
			"Y21.W": [[0, 4]],
			"Y21": [[0, 5]],
			"Y21.E": [[0, 6]],
			"Cornell OS W": [[0, 7]],
			"Cornell OS E": [[1, 0]],
			"L10.W": [[1, 1]],
			"L10": [[1, 2]],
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

		for name, bits in self.DwarfSignals:
			hs = DwarfSignal(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			signals[name] = hs

		for name, bits in self.HighSignals:
			hs = HighSignal(box, name, self.images)
			for bx in range(3):
				self.widgetMap[tuple(bits[bx])] = [hs, bx]

			signals[name] = hs

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		for n in sorted(signals.keys()):
			hsz.Add(signals[n])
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
