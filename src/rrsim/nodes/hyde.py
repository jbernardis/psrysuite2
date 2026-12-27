import wx

from rrsim.nodedlg import NodeDlg
from rrsim.rrwidget import SwitchControl
from rrsim.blocknamemap import BlockNameMap


class MySwitchControl(SwitchControl):
	def __init__(self, parent, name, images):
		SwitchControl.__init__(self, parent, name, images)
		self.dlg = parent.GetParent()
		self.dlg.SetSwitchValue(self.name, self.GetPosition(), self.position)

	def UpdateBits(self, bx, val):
		SwitchControl.UpdateBits(self, bx, val)
		self.dlg.SetSwitchValue(self.name, self.GetPosition(), self.position)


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

		self.RouteGroups = {
			"West Hyde West": {
				"H30 West": {"pos": [0, 3], "init": 0},
				"H31 West": {"pos": [0, 4], "init": 0},
				"H32 West": {"pos": [0, 5], "init": 0},
				"H33 West": {"pos": [0, 2], "init": 0},
				"H34 West": {"pos": [0, 1], "init": 0},
				"H12 West": {"pos": [0, 0], "init": 1},
			},
			"West Hyde East": {
				"H22 West": {"pos": [0, 6], "init": 1},
				"H43 West": {"pos": [0, 7], "init": 0},
				"H42 West": {"pos": [1, 0], "init": 0},
				"H41 West": {"pos": [1, 1], "init": 0},
			},
			"East Hyde West": {
				"H31 East": {"pos": [2, 3], "init": 0},
				"H32 East": {"pos": [2, 2], "init": 0},
				"H33 East": {"pos": [2, 1], "init": 0},
				"H34 East": {"pos": [2, 0], "init": 0},
				"H12 East": {"pos": [1, 7], "init": 1},
			},
			"East Hyde East": {
				"H22 East": {"pos": [1, 5], "init": 1},
				"H43 East": {"pos": [1, 4], "init": 0},
				"H42 East": {"pos": [1, 3], "init": 0},
				"H41 East": {"pos": [1, 2], "init": 0},
				"H40 East": {"pos": [1, 6], "init": 0},
			},
		}

		self.BlockOccupancies = {
			"H21": [[2, 4]],
			"H21.E": [[2, 5]],
			BlockNameMap["HOSWW2"]: [[2, 6]],
			BlockNameMap["HOSWW"]: [[2, 7]],
			BlockNameMap["HOSWE"]: [[3, 0]],
			"H31": [[3, 1]],
			"H32": [[3, 2]],
			"H33": [[3, 3]],
			"H34": [[3, 4]],
			"H12": [[3, 5]],
			"H22": [[3, 6]],
			"H43": [[3, 7]],
			"H42": [[4, 0]],
			"H41": [[4, 1]],
			"H40": [[4, 2]],
			BlockNameMap["HOSEW"]: [[4, 3]],
			BlockNameMap["HOSEE"]: [[4, 4]],
			"H13.W": [[4, 5]],
			"H13": [[4, 6]],
		}

		self.SwitchValues = {}

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.OBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.SwitchControlBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.OccupancyIndBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.BreakerIndBox()
		hsz.Add(box)
		hsz.AddSpacer(15)

		box = self.StopRelayBox()
		hsz.Add(box)
		hsz.AddSpacer(5)

		vsz.Add(hsz)
		vsz.AddSpacer(5)

		box = self.IBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.RouteSelectionBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.BlockOccupancyBox(linemax=10)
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

	def SetRouteSelections(self, HWW, HWE, HEW, HEE):
		for rtgroup in self.RouteGroups.keys():
			lkeys = list(self.RouteGroups[rtgroup].keys())
			for i in range(len(lkeys)):
				if lkeys[i] in [HWW, HWE, HEW, HEE]:
					rg = self.RouteGroupWidgetMap.get(rtgroup, None)
					if rg is not None:
						rg.SetSelection(i)

					self.SendRouteSelectionValue(rtgroup, i)

	def SwitchControlBox(self):
		# Override the parents switchcontrolbox to use my own widget class
		box = wx.StaticBox(self, wx.ID_ANY, "Turnout Controls")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.SwitchControls:
			hs = MySwitchControl(box, name, self.images)
			for bx in range(2):
				self.widgetMap[tuple(bits[bx])] = [hs, bx]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def SetSwitchValue(self, swname, swval, swpos):
		self.SwitchValues[swname] = swval
		if len(self.SwitchValues) != len(self.SwitchControls):
			# Do not have all switches recorded yet: len(self.SwitchValues) != len(self.SwitchControls)
			return

		if not self.parent.PerformTriggeredActionCheck():
			return

		HWW2 = 1 if self.SwitchValues["HSw7"] == 'N' else 0
		pos = self.RouteGroups["West Hyde West"]["H30 West"]["pos"]
		lby = [pos[0]]
		lbi = [pos[1]]
		lval = [HWW2]

		HSw7 = self.SwitchValues["HSw7"]
		HSw3 = self.SwitchValues["HSw3"]
		HSw1 = self.SwitchValues["HSw1"]

		if HSw1 == 'R':
			if HSw3 == 'R':
				if HSw7 == 'R':
					HWW = "H31 West"
				else:
					HWW = "H32 West"
			else:
				HWW = "H33 West"
		else:
			if HSw3 == 'R':
				HWW = "H34 West"
			else:
				HWW = "H12 West"

		for r in self.RouteGroups["West Hyde West"].keys():
			pos = self.RouteGroups["West Hyde West"][r]["pos"]
			v = 1 if r == HWW else 0
			lby.append(pos[0])
			lbi.append(pos[1])
			lval.append(v)

		HSw9 = self.SwitchValues["HSw9"]
		HSw11 = self.SwitchValues["HSw11"]

		if HSw9 == 'N':
			if HSw11 == 'N':
				HWE = "H22 West"
			else:
				HWE = "H43 West"
		else:
			if HSw11 == 'N':
				HWE = "H42 West"
			else:
				HWE = "H41 West"

		for r in self.RouteGroups["West Hyde East"].keys():
			pos = self.RouteGroups["West Hyde East"][r]["pos"]
			v = 1 if r == HWE else 0
			lby.append(pos[0])
			lbi.append(pos[1])
			lval.append(v)

		HSw15 = self.SwitchValues["HSw15"]
		HSw17 = self.SwitchValues["HSw17"]
		HSw19 = self.SwitchValues["HSw19"]
		HSw21 = self.SwitchValues["HSw21"]

		if HSw21 == 'R':
			HEW = "H31 East"
		elif HSw19 == 'R':
			HEW = "H32 East"
		elif HSw17 == 'R':
			HEW = "H33 East"
		elif HSw15 == 'R':
			HEW = "H34 East"
		else:
			HEW = "H12 East"

		for r in self.RouteGroups["East Hyde West"].keys():
			pos = self.RouteGroups["East Hyde West"][r]["pos"]
			v = 1 if r == HEW else 0
			lby.append(pos[0])
			lbi.append(pos[1])
			lval.append(v)

		HSw23 = self.SwitchValues["HSw23"]
		HSw25 = self.SwitchValues["HSw25"]
		HSw27 = self.SwitchValues["HSw27"]
		HSw29 = self.SwitchValues["HSw29"]

		if HSw29 == 'R':
			HEE = "H40 East"
		elif HSw27 == 'N':
			HEE = "H22 East"
		elif HSw25 == 'R':
			HEE = "H43 East"
		elif HSw23 == 'R':
			HEE = "H42 East"
		else:
			HEE = "H41 East"

		for r in self.RouteGroups["East Hyde East"].keys():
			pos = self.RouteGroups["East Hyde East"][r]["pos"]
			v = 1 if r == HEE else 0
			lby.append(pos[0])
			lbi.append(pos[1])
			lval.append(v)

		self.rrbus.SetInputBits(self.address, lby, lbi, lval)

		self.SetRouteSelections(HWW, HWE, HEW, HEE)


