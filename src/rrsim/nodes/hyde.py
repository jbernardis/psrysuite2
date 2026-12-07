import wx

from rrsim.nodedlg import NodeDlg


class Hyde(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.SwitchControls = [
			["HSw1", [[0, 0], [0, 1]]],
			["HSw3", [[0, 2], [0, 3]]],
			["HSw7", [[0, 4], [0, 5]]],
			["HSw9", [[0, 6], [0, 7]]],
			["HSw11", [[1, 0], [1, 1]]],
			["HSw23", [[1, 2], [1, 3]]],
			["HSw25", [[1, 4], [1, 5]]],
			["HSw27", [[1, 6], [1, 7]]],
			["HSw29", [[2, 0], [2, 1]]],
			["HSw15", [[2, 2], [2, 3]]],
			["HSw17", [[2, 4], [2, 5]]],
			["HSw19", [[2, 6], [2, 7]]],
			["HSw21", [[3, 0], [3, 1]]],
		]

		self.StopRelays = [
			["H21", [[3, 6]]],
			["H13", [[3, 7]]],
		]

		self.OccupancyIndicators = [
			["H30", [[3, 2]]],
			["H10", [[3, 3]]],
			["H23", [[3, 4]]],
			["N25", [[3, 5]]],
		]

		self.BreakerIndicators = [
			["Hyde Junction", [[4, 0]]],
			["Hyde West", [[4, 1]]],
			["Hyde East", [[4, 2]]],
			["Hyde West Power", [[4, 3]]],
			["Hyde East Power", [[4, 4]]],

		]

		# self.SwitchPositions = {
		# 	"SSw15": {"pos": [[0, 0], [0, 1]], "init": 0},
		# 	"SSw17": {"pos": [[0, 2], [0, 3]], "init": 0},
		# 	"SSw19": {"pos": [[0, 4], [0, 5]], "init": 0},
		# }
		#
		# self.BlockOccupancies = {
		# 	"H20": [[0, 6]],
		# 	"H20.E": [[0, 7]],
		# 	"P42.W": [[1, 0]],
		# 	"P42": [[1, 1]],
		# 	"P42.E": [[1, 2]],
		# 	"Hyde Jct OS W": [[1, 3]],
		# 	"Hyde Jct OS M": [[1, 4]],
		# 	"Hyde Jct OS E": [[1, 5]],
		# 	"H11.W": [[1, 6]],
		# 	"H11": [[1, 7]],
		# }
		#
		# self.TriggeredActions = {
		# 	(1, 7, 1): [[self.address, 0, 0, 1], [self.address, 0, 1, 0]],
		# 	(2, 0, 1): [[self.address, 0, 0, 0], [self.address, 0, 1, 1]],
		# 	(2, 1, 1): [[self.address, 0, 2, 1], [self.address, 0, 3, 0]],
		# 	(2, 2, 1): [[self.address, 0, 2, 0], [self.address, 0, 3, 1]],
		# 	(2, 3, 1): [[self.address, 0, 4, 1], [self.address, 0, 5, 0]],
		# 	(2, 4, 1): [[self.address, 0, 4, 0], [self.address, 0, 5, 1]],
		# }
		#

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.SwitchControlBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.OccupancyIndBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.StopRelayBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.BreakerIndBox()
		vsz.Add(box)
		vsz.AddSpacer(5)
		#
		# box = self.SwitchPositionBox()
		# vsz.Add(box)
		# vsz.AddSpacer(5)
		#
		# box = self.BlockOccupancyBox()
		# vsz.Add(box)
		# vsz.AddSpacer(5)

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
