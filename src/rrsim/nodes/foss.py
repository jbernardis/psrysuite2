import wx

from rrsim.nodedlg import NodeDlg
from rrsim.rrwidget import HighSignal, StopRelay,\
	BlockOccupancy, Indicator


class Foss(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["D10R", [[0, 0], [0, 1], [0, 2]]],
			["D12R", [[0, 3], [0, 4], [0, 5]]],
			["D10L", [[1, 0], [1, 1], [1, 2]]],
			["D12L", [[1, 3], [1, 4], [1, 5]]],
			["R10W", [[2, 3], [2, 4], [2, 5]]],
		]

		self.StopRelays = [
			["D21", [[1, 6]]],
			["S10", [[1, 7]]],
			["R10", [[2, 1]]],
		]

		self.Indicators = [
			["RXO", [[2, 2]]]
		]

		self.BlockOccupancies = {
			"D21.W": [[0, 0]],
			"D21A": [[0, 1]],
			"D21B": [[0, 2]],
			"D21.E": [[0, 3]],
			"Foss OS W": [[0, 4]],
			"Foss OS E": [[0, 5]],
			"S10.W": [[0, 6]],
			"S10A": [[0, 7]],
			"S10B": [[1, 0]],
			"S10C": [[1, 1]],
			"S10.E": [[1, 2]],
			"R10.W": [[1, 3]],
			"R10A": [[1, 4]],
			"R10B": [[1, 5]],
			"R10C": [[1, 6]],
			"R11": [[1, 7]],
			"R12": [[2, 0]],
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
		pass
		# for swname in self.SwitchPositions.keys():
		# 	init = self.SwitchPositions[swname]["init"]
		# 	self.SendSwitchPositionValue(swname, init)
