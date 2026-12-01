import wx
import logging

from rrsim.rrwidget import DwarfSignal, SlowSignal, SwitchPosition, BlockOccupancy


class Kale(wx.Dialog):
	def __init__(self, parent, rrbus, address, images):
		wx.Dialog.__init__(self, parent, wx.ID_ANY, "Kale", size=wx.Size(400, 400))
		self.parent = parent
		self.rrbus = rrbus
		self.address = address
		self.SetTitle("Kale (0x%02x)" % address)
		self.images = images
		self.obytes = [b'\x00' for _ in range(3)]
		self.Bind(wx.EVT_CLOSE, self.onClose)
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
			"Kale OS 1": [[2, 5]],
			"Kale OS 2": [[2, 4]],
			"Kale OS 3": [[2, 6]],
			"Kale OS 4": [[1, 7]],
			"Y50": [[2, 3]],
			"Y51": [[2, 2]],
			"Y52": [[2, 1]],
			"Y53": [[2, 0]],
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
		pass
		# for swname in self.SwitchPositions.keys():
		# 	init = self.SwitchPositions[swname]["init"]
		# 	self.SendSwitchPositionValue(swname, init)

	def OnSwitchPosition(self, event):
		rb = event.GetEventObject()
		name = rb.GetLabel()
		choice = event.GetInt()
		self.SendSwitchPositionValue(name, choice)

	def SendSwitchPositionValue(self, name, choice):
		lbytes = []
		lbits = []
		lvalues = []
		for i in range(2):
			value = 1 if i == choice else 0
			switchpos = self.SwitchPositions[name]["pos"][i]
			lbytes.append(switchpos[0])
			lbits.append(switchpos[1])
			lvalues.append(value)

		self.rrbus.SetInputBits(self.address, lbytes, lbits, lvalues)

	def OnBlockOccupancy(self, event):
		cb = event.GetEventObject()
		name = cb.GetLabel()
		occ = 1 if cb.IsChecked() else 0
		self.SendBlockOccupancyValue(name, occ)

	def SendBlockOccupancyValue(self, name, value):
		occpos = self.BlockOccupancies[name][0]
		self.rrbus.SetInputBits(self.address, [occpos[0]], [occpos[1]], [value])

	def UpdateBits(self, obytes, changedBits):
		# print("Yard update: %s   %s" % (str(obytes), str(changedBits)))
		self.obytes = [b for b in obytes]
		for by, bi, val in changedBits:
			if (by, bi) in self.widgetMap:
				# print("Byte %d bit %d value %d triggers" % (by, bi, val))
				widget, bx = self.widgetMap[(by, bi)]
				widget.UpdateBits(bx, val)
		self.Layout()
		self.Refresh()

	def onClose(self, _):
		self.Hide()

