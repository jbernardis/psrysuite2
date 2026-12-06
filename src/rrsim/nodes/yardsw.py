import wx

from rrsim.nodedlg import NodeDlg, YARD, KALE, EASTJCT, CORNELL
from rrsim.rrwidget import SwitchControl, Button


class YardSW(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SwitchControls = [
			["YSw1", [[0, 0], [0, 1]]],
			["YSw3", [[0, 2], [0, 3]]],

			["YSw7", [[0, 4], [0, 5]]],
			["YSw9", [[0, 6], [0, 7]]],
			["YSw11", [[1, 0], [1, 1]]],

			["YSw17", [[1, 2], [1, 3]]],
			["YSw19", [[1, 4], [1, 5]]],
			["YSw21", [[1, 6], [1, 7]]],
			["YSw23", [[2, 0], [2, 1]]],
			["YSw25", [[2, 2], [2, 3]]],
			["YSw27", [[2, 4], [2, 5]]],
			["YSw29", [[2, 6], [2, 7]]],

			["YSw33", [[3, 0], [3, 1]]],
		]

		self.Buttons = [
			["Y81 E", [[4, 0]]],
			["Y82 E", [[4, 1]]],
			["Y83 E", [[4, 2]]],
			["Y84 E", [[4, 3]]],
			["Y81 W", [[4, 4]]],
			["Y82 W", [[4, 5]]],
			["Y83 W", [[4, 6]]],
			["Y83 W", [[4, 7]]],
		]

		self.TriggeredActions = {
			#  Sw1 and 3 in Cornell
			(0, 0, 1): [[CORNELL, 0, 0, 1], [CORNELL, 0, 1, 0]],
			(0, 1, 1): [[CORNELL, 0, 0, 0], [CORNELL, 0, 1, 1]],
			(0, 2, 1): [[CORNELL, 0, 2, 1], [CORNELL, 0, 3, 0]],
			(0, 3, 1): [[CORNELL, 0, 2, 0], [CORNELL, 0, 3, 1]],

			# Sw7, 9, and 11 in East End Jct
			(0, 4, 1): [[EASTJCT, 0, 0, 1], [EASTJCT, 0, 1, 0]],
			(0, 5, 1): [[EASTJCT, 0, 0, 0], [EASTJCT, 0, 1, 1]],
			(0, 6, 1): [[EASTJCT, 0, 2, 1], [EASTJCT, 0, 3, 0]],
			(0, 7, 1): [[EASTJCT, 0, 2, 0], [EASTJCT, 0, 3, 1]],
			(1, 0, 1): [[EASTJCT, 0, 4, 1], [EASTJCT, 0, 5, 0]],
			(1, 1, 1): [[EASTJCT, 0, 4, 0], [EASTJCT, 0, 5, 1]],

			# Sw 17, 19, 21, 23, 25, 27, and 29 in Kale
			(1, 2, 1): [[KALE, 0, 0, 1], [KALE, 0, 1, 0]],
			(1, 3, 1): [[KALE, 0, 0, 0], [KALE, 0, 1, 1]],
			(1, 4, 1): [[KALE, 0, 2, 1], [KALE, 0, 3, 0]],
			(1, 5, 1): [[KALE, 0, 2, 0], [KALE, 0, 3, 1]],
			(1, 6, 1): [[KALE, 0, 4, 1], [KALE, 0, 5, 0]],
			(1, 7, 1): [[KALE, 0, 4, 0], [KALE, 0, 5, 1]],
			(2, 0, 1): [[KALE, 0, 6, 1], [KALE, 0, 7, 0]],
			(2, 1, 1): [[KALE, 0, 6, 0], [KALE, 0, 7, 1]],
			(2, 2, 1): [[KALE, 1, 0, 1], [KALE, 1, 1, 0]],
			(2, 3, 1): [[KALE, 1, 0, 0], [KALE, 1, 1, 1]],
			(2, 4, 1): [[KALE, 1, 2, 1], [KALE, 1, 3, 0]],
			(2, 5, 1): [[KALE, 1, 2, 0], [KALE, 1, 3, 1]],
			(2, 6, 1): [[KALE, 1, 4, 1], [KALE, 1, 5, 0]],
			(2, 7, 1): [[KALE, 1, 4, 0], [KALE, 1, 5, 1]],

			# Sw33 in Yard
			(3, 0, 1): [[YARD, 0, 0, 1], [YARD, 0, 1, 0]],
			(3, 1, 1): [[YARD, 0, 0, 0], [YARD, 0, 1, 1]],

			# Waterman East button group
			(4, 0, 1): [[YARD, 3, 3, 1], [YARD, 3, 4, 0], [YARD, 3, 5, 0], [YARD, 3, 6, 0]],
			(4, 1, 1): [[YARD, 3, 3, 0], [YARD, 3, 4, 1], [YARD, 3, 5, 0], [YARD, 3, 6, 0]],
			(4, 2, 1): [[YARD, 3, 3, 0], [YARD, 3, 4, 0], [YARD, 3, 5, 1], [YARD, 3, 6, 0]],
			(4, 3, 1): [[YARD, 3, 3, 0], [YARD, 3, 4, 0], [YARD, 3, 5, 0], [YARD, 3, 6, 1]],

			# Waterman West button group
			(4, 4, 1): [[YARD, 3, 7, 1], [YARD, 4, 0, 0], [YARD, 4, 1, 0], [YARD, 4, 2, 0]],
			(4, 5, 1): [[YARD, 3, 7, 0], [YARD, 4, 0, 1], [YARD, 4, 1, 0], [YARD, 4, 2, 0]],
			(4, 6, 1): [[YARD, 3, 7, 0], [YARD, 4, 0, 0], [YARD, 4, 1, 1], [YARD, 4, 2, 0]],
			(4, 7, 1): [[YARD, 3, 7, 0], [YARD, 4, 0, 0], [YARD, 4, 1, 0], [YARD, 4, 2, 1]],
		}

		self.widgetMap = {}

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.SwitchControlBox()
		# box = wx.StaticBox(self, wx.ID_ANY, "Turnout Controls")
		# topBorder, otherBorder = box.GetBordersForSizer()
		# bsizer = wx.BoxSizer(wx.VERTICAL)
		# bsizer.AddSpacer(topBorder)
		#
		# hsz = wx.BoxSizer(wx.HORIZONTAL)
		#
		# for name, bits in self.SwitchControls:
		# 	hs = SwitchControl(box, name, self.images)
		# 	for bx in range(2):
		# 		self.widgetMap[tuple(bits[bx])] = [hs, bx]
		#
		# 	hsz.Add(hs)
		#
		# bsizer.Add(hsz)
		# box.SetSizer(bsizer)
		#
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Buttons")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.Buttons:
			hs = Button(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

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
