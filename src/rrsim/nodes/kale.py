import wx

from rrsim.nodedlg import NodeDlg
from rrsim.rrwidget import DwarfSignal, SlowSignal, SwitchPosition, BlockOccupancy


class Kale(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.DwarfSignals = [
			["Y20D", [[0, 7]]],
			["Y20H", [[0, 6]]],
			["Y22L", [[0, 0]]],
			["Y24LA", [[0, 4]]],
			["Y24LB", [[0, 5]]],
			["Y26LA", [[0, 1]]],
			["Y26LB", [[0, 2]]],
			["Y26LC", [[0, 3]]],
			["Y26R", [[1, 0]]],
		]

		self.SlowSignals = [
			["Y22R", [[1, 1], [1, 2]]],
		]

		self.SwitchPositions = {
			"YSw17": {"pos": [[0, 0], [0, 1]], "init": 0},
			"YSw19": {"pos": [[0, 2], [0, 3]], "init": 0},
			"YSw21": {"pos": [[0, 4], [0, 5]], "init": 0},
			"YSw23": {"pos": [[0, 6], [0, 7]], "init": 0},
			"YSw25": {"pos": [[1, 0], [1, 1]], "init": 0},
			"YSw27": {"pos": [[1, 2], [1, 3]], "init": 0},
			"YSw29": {"pos": [[1, 4], [1, 5]], "init": 0},
		}

		self.BlockOccupancies = {
			"Y10": [[2, 7]],
			"Y30": [[1, 6]],
			"Y50": [[2, 3]],
			"Y51": [[2, 2]],
			"Y52": [[2, 1]],
			"Y53": [[2, 0]],
			"Kale OS 1": [[2, 5]],
			"Kale OS 2": [[2, 4]],
			"Kale OS 3": [[2, 6]],
			"Kale OS 4": [[1, 7]],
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

		for name, bits in self.SlowSignals:
			hs = SlowSignal(box, name, self.images)
			for bx in range(2):
				self.widgetMap[tuple(bits[bx])] = [hs, bx]

			signals[name] = hs

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		for n in sorted(signals.keys()):
			hsz.Add(signals[n])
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
