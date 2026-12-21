import wx

from rrsim.nodedlg import NodeDlg, GREENMTN, CLIFF


class Sheffield(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.Buttons = {
			"Sheffield East": [
				["C44 E", [[1, 2]]],
				["C43 E", [[1, 1]]],
				["C42 E", [[1, 0]]],
				["C41 E", [[0, 7]]],
				["C40 E", [[0, 6]]],
				["C21 E", [[0, 5]]],
				["C50 E", [[0, 4]]],
				["C51 E", [[0, 3]]],
				["C52 E", [[0, 2]]],
				["C53 E", [[0, 1]]],
				["C54 E", [[0, 0]]],
			],

			"Sheffield West": [
				["C44 W", [[2, 5]]],
				["C43 W", [[2, 4]]],
				["C42 W", [[2, 3]]],
				["C41 W", [[2, 2]]],
				["C40 W", [[2, 1]]],
				["C21 W", [[2, 0]]],
				["C50 W", [[1, 7]]],
				["C51 W", [[1, 6]]],
				["C52 W", [[1, 5]]],
				["C53 W", [[1, 4]]],
				["C54 W", [[1, 3]]],
			],
			"Green Mountain East": [
				["G12 E", [[3, 1]]],
				["G10 E", [[3, 0]]],
				["C10 E", [[2, 7]]],
				["C30 E", [[2, 6]]],
			],
			"Green Mountain West": [
				["G21 W", [[3, 5]]],
				["C10 W", [[3, 4]]],
				["C30 W", [[3, 2]]],
				["C31 W", [[3, 3]]],
			]
		}

		self.RouteGroups = {
			"Sheffield B East": {
				"C50 East": {"pos": [0, 0], "init": 1},
				"C51 East": {"pos": [0, 1], "init": 0},
				"C52 East": {"pos": [0, 2], "init": 0},
				"C53 East": {"pos": [0, 3], "init": 0},
				"C54 East": {"pos": [0, 4], "init": 0},
			},
			"Sheffield B West": {
				"C50 West": {"pos": [0, 5], "init": 1},
				"C51 West": {"pos": [0, 6], "init": 0},
				"C52 West": {"pos": [0, 7], "init": 0},
				"C53 West": {"pos": [1, 0], "init": 0},
				"C54 West": {"pos": [1, 1], "init": 0},
			},
		}

		self.BlockOccupancies = {
			"C50": [[1, 2]],
			"C51": [[1, 3]],
			"C52": [[1, 4]],
			"C53": [[1, 5]],
			"C54": [[1, 6]],
		}

		BtnC30E = (2, 6, 1)
		BtnC10E = (2, 7, 1)
		BtnG10E = (3, 0, 1)
		BtnG12E = (3, 1, 1)
		BtnC30W = (3, 2, 1)
		BtnC31W = (3, 3, 1)
		BtnC10W = (3, 4, 1)
		BtnG21W = (3, 5, 1)

		BtnC50E = (0, 4, 1)
		BtnC51E = (0, 3, 1)
		BtnC52E = (0, 2, 1)
		BtnC53E = (0, 1, 1)
		BtnC54E = (0, 0, 1)
		BtnC50W = (1, 7, 1)
		BtnC51W = (1, 6, 1)
		BtnC52W = (1, 5, 1)
		BtnC53W = (1, 4, 1)
		BtnC54W = (1, 3, 1)

		BtnC44E = (1, 2, 1)
		BtnC43E = (1, 1, 1)
		BtnC42E = (1, 0, 1)
		BtnC41E = (0, 7, 1)
		BtnC40E = (0, 6, 1)
		BtnC21E = (0, 5, 1)
		BtnC44W = (2, 5, 1)
		BtnC43W = (2, 4, 1)
		BtnC42W = (2, 3, 1)
		BtnC41W = (2, 2, 1)
		BtnC40W = (2, 1, 1)
		BtnC21W = (2, 0, 1)

		self.TriggeredActions = {
			BtnC30E: [[GREENMTN, 0, 0, 1], [GREENMTN, 0, 1, 0], [GREENMTN, 0, 2, 0], [GREENMTN, 0, 3, 0]],
			BtnC10E: [[GREENMTN, 0, 0, 0], [GREENMTN, 0, 1, 1], [GREENMTN, 0, 2, 0], [GREENMTN, 0, 3, 0]],
			BtnG10E: [[GREENMTN, 0, 0, 0], [GREENMTN, 0, 1, 0], [GREENMTN, 0, 2, 1], [GREENMTN, 0, 3, 0]],
			BtnG12E: [[GREENMTN, 0, 0, 0], [GREENMTN, 0, 1, 0], [GREENMTN, 0, 2, 0], [GREENMTN, 0, 3, 1]],

			BtnC31W: [[GREENMTN, 0, 4, 1], [GREENMTN, 0, 5, 0], [GREENMTN, 0, 6, 0], [GREENMTN, 0, 7, 0]],
			BtnC30W: [[GREENMTN, 0, 4, 0], [GREENMTN, 0, 5, 1], [GREENMTN, 0, 6, 0], [GREENMTN, 0, 7, 0]],
			BtnC10W: [[GREENMTN, 0, 4, 0], [GREENMTN, 0, 5, 0], [GREENMTN, 0, 6, 1], [GREENMTN, 0, 7, 0]],
			BtnG21W: [[GREENMTN, 0, 4, 0], [GREENMTN, 0, 5, 0], [GREENMTN, 0, 6, 0], [GREENMTN, 0, 7, 1]],

			BtnC50E: [[self.address, 0, 0, 1], [self.address, 0, 1, 0], [self.address, 0, 2, 0], [self.address, 0, 3, 0], [self.address, 0, 4, 0]],
			BtnC51E: [[self.address, 0, 0, 0], [self.address, 0, 1, 1], [self.address, 0, 2, 0], [self.address, 0, 3, 0], [self.address, 0, 4, 0]],
			BtnC52E: [[self.address, 0, 0, 0], [self.address, 0, 1, 0], [self.address, 0, 2, 1], [self.address, 0, 3, 0], [self.address, 0, 4, 0]],
			BtnC53E: [[self.address, 0, 0, 0], [self.address, 0, 1, 0], [self.address, 0, 2, 0], [self.address, 0, 3, 1], [self.address, 0, 4, 1]],
			BtnC54E: [[self.address, 0, 0, 0], [self.address, 0, 1, 0], [self.address, 0, 2, 0], [self.address, 0, 3, 0], [self.address, 0, 4, 0]],

			BtnC50W: [[self.address, 0, 5, 1], [self.address, 0, 6, 0], [self.address, 0, 7, 0], [self.address, 1, 0, 0], [self.address, 1, 1, 0]],
			BtnC51W: [[self.address, 0, 5, 0], [self.address, 0, 6, 1], [self.address, 0, 7, 0], [self.address, 1, 0, 0], [self.address, 1, 1, 0]],
			BtnC52W: [[self.address, 0, 5, 0], [self.address, 0, 6, 0], [self.address, 0, 7, 1], [self.address, 1, 0, 0], [self.address, 1, 1, 0]],
			BtnC53W: [[self.address, 0, 5, 0], [self.address, 0, 6, 0], [self.address, 0, 7, 0], [self.address, 1, 0, 1], [self.address, 1, 1, 0]],
			BtnC54W: [[self.address, 0, 5, 0], [self.address, 0, 6, 0], [self.address, 0, 7, 0], [self.address, 1, 0, 0], [self.address, 1, 1, 1]],

			BtnC44E: [[CLIFF, 0, 2, 1], [CLIFF, 0, 3, 0], [CLIFF, 0, 4, 0], [CLIFF, 0, 5, 0], [CLIFF, 0, 1, 0], [CLIFF, 0, 0, 0]],
			BtnC43E: [[CLIFF, 0, 2, 0], [CLIFF, 0, 3, 1], [CLIFF, 0, 4, 0], [CLIFF, 0, 5, 0], [CLIFF, 0, 1, 0], [CLIFF, 0, 0, 0]],
			BtnC42E: [[CLIFF, 0, 2, 0], [CLIFF, 0, 3, 0], [CLIFF, 0, 4, 1], [CLIFF, 0, 5, 0], [CLIFF, 0, 1, 0], [CLIFF, 0, 0, 0]],
			BtnC41E: [[CLIFF, 0, 2, 0], [CLIFF, 0, 3, 0], [CLIFF, 0, 4, 0], [CLIFF, 0, 5, 1], [CLIFF, 0, 1, 0], [CLIFF, 0, 0, 0]],
			BtnC40E: [[CLIFF, 0, 2, 0], [CLIFF, 0, 3, 0], [CLIFF, 0, 4, 0], [CLIFF, 0, 5, 0], [CLIFF, 0, 1, 1], [CLIFF, 0, 0, 0]],
			BtnC21E: [[CLIFF, 0, 2, 0], [CLIFF, 0, 3, 0], [CLIFF, 0, 4, 0], [CLIFF, 0, 5, 0], [CLIFF, 0, 1, 0], [CLIFF, 0, 0, 1]],

			BtnC44W: [[CLIFF, 1, 2, 1], [CLIFF, 1, 3, 0], [CLIFF, 0, 7, 0], [CLIFF, 0, 6, 0], [CLIFF, 1, 1, 0], [CLIFF, 1, 0, 0]],
			BtnC43W: [[CLIFF, 1, 2, 0], [CLIFF, 1, 3, 1], [CLIFF, 0, 7, 0], [CLIFF, 0, 6, 0], [CLIFF, 1, 1, 0], [CLIFF, 1, 0, 0]],
			BtnC42W: [[CLIFF, 1, 2, 0], [CLIFF, 1, 3, 0], [CLIFF, 0, 7, 1], [CLIFF, 0, 6, 0], [CLIFF, 1, 1, 0], [CLIFF, 1, 0, 0]],
			BtnC41W: [[CLIFF, 1, 2, 0], [CLIFF, 1, 3, 0], [CLIFF, 0, 7, 0], [CLIFF, 0, 6, 1], [CLIFF, 1, 1, 0], [CLIFF, 1, 0, 0]],
			BtnC40W: [[CLIFF, 1, 2, 0], [CLIFF, 1, 3, 0], [CLIFF, 0, 7, 0], [CLIFF, 0, 6, 0], [CLIFF, 1, 1, 1], [CLIFF, 1, 0, 0]],
			BtnC21W: [[CLIFF, 1, 2, 0], [CLIFF, 1, 3, 0], [CLIFF, 0, 7, 0], [CLIFF, 0, 6, 0], [CLIFF, 1, 1, 0], [CLIFF, 1, 0, 1]],

		}

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.OBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.ButtonBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.IBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.RouteSelectionBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.BlockOccupancyBox()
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
