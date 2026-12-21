import wx

from rrsim.nodedlg import NodeDlg, NASSAUE, NASSAUW
from rrsim.rrwidget import Button


westOuter = ["T12", "N60", "N11", "N21"]
westInner = ["W10", "N32W", "N31W", "N12W", "N22W", "N41W", "N42W", "W20W"]

eastOuter = ["R10", "B10", "B20"]
eastInner = ["W11", "N32E", "N31E", "N12E", "N22E", "N41E", "N42E", "W20E"]

NXMap = {
	"T12": {
		"W10": [["NSw25", "N"]]
	},

	"N60": {
		"W10": [["NSw21", "N"], ["NSw23", "R"], ["NSw25", "R"], ["NSw27", "N"]],
		"N32W": [["NSw21", "N"], ["NSw23", "R"], ["NSw25", "N"], ["NSw27", "N"]],
		"N31W": [["NSw21", "N"], ["NSw23", "N"], ["NSw27", "N"]],
		"N12W": [["NSw21", "N"], ["NSw27", "R"], ["NSw29", "N"]],
		"N22W": [["NSw27", "R"], ["NSw29", "R"], ["NSw31", "N"]],
		"N41W": [["NSw27", "R"], ["NSw29", "R"], ["NSw31", "R"], ["NSw33", "R"]],
		"N42W": [["NSw27", "R"], ["NSw29", "R"], ["NSw31", "R"], ["NSw33", "N"], ["NSw35", "R"]],
		"W20W": [["NSw27", "R"], ["NSw29", "R"], ["NSw31", "R"], ["NSw33", "N"], ["NSw35", "N"]],
	},

	"N11": {
		"W10": [["NSw19", "N"], ["NSw21", "R"], ["NSw23", "R"], ["NSw25", "R"], ["NSw27", "N"], ["NSw29", "N"]],
		"N32W": [["NSw19", "N"], ["NSw21", "R"], ["NSw23", "R"], ["NSw25", "N"], ["NSw27", "N"], ["NSw29", "N"]],
		"N31W": [["NSw19", "N"], ["NSw21", "R"], ["NSw23", "N"], ["NSw27", "N"], ["NSw29", "N"]],
		"N12W": [["NSw19", "N"], ["NSw21", "N"], ["NSw27", "N"], ["NSw29", "N"]],
		"N22W": [["NSw19", "N"], ["NSw27", "N"], ["NSw29", "R"], ["NSw31", "N"]],
		"N41W": [["NSw19", "N"], ["NSw27", "N"], ["NSw29", "R"], ["NSw31", "R"], ["NSw33", "R"]],
		"N42W": [["NSw19", "N"], ["NSw27", "N"], ["NSw29", "R"], ["NSw31", "R"], ["NSw33", "N"], ["NSw35", "R"]],
		"W20W": [["NSw19", "N"], ["NSw27", "N"], ["NSw29", "R"], ["NSw31", "R"], ["NSw33", "N"], ["NSw35", "N"]],
	},

	"N21": {
		"W10": [["NSw19", "R"], ["NSw21", "R"], ["NSw23", "R"], ["NSw25", "R"], ["NSw27", "N"], ["NSw29", "N"]],
		"N32W": [["NSw19", "R"], ["NSw21", "R"], ["NSw23", "R"], ["NSw25", "N"], ["NSw27", "N"], ["NSw29", "N"]],
		"N31W": [["NSw19", "R"], ["NSw21", "R"], ["NSw23", "N"], ["NSw27", "N"], ["NSw29", "N"]],
		"N12W": [["NSw19", "R"], ["NSw21", "N"], ["NSw27", "N"], ["NSw29", "N"]],
		"N22W": [["NSw19", "N"], ["NSw29", "N"], ["NSw31", "N"]],
		"N41W": [["NSw19", "N"], ["NSw29", "N"], ["NSw31", "R"], ["NSw33", "R"]],
		"N42W": [["NSw19", "N"], ["NSw29", "N"], ["NSw31", "R"], ["NSw33", "N"], ["NSw35", "R"]],
		"W20W": [["NSw19", "N"], ["NSw29", "N"], ["NSw31", "R"], ["NSw33", "N"], ["NSw35", "N"]],
	},
	"R10": {
		"W11": [["NSw47", "N"], ["NSw55", "N"]],
		"N32E": [["NSw51", "N"], ["NSw53", "R"], ["NSw55", "N"], ["NSw45", "N"], ["NSw47", "R"]],
		"N31E": [["NSw51", "R"], ["NSw53", "R"], ["NSw55", "N"], ["NSw45", "N"], ["NSw47", "R"]],
		"N12E": [["NSw53", "N"], ["NSw55", "N"], ["NSw45", "N"], ["NSw47", "R"]],
		"N22E": [["NSw43", "N"], ["NSw45", "R"], ["NSw47", "R"]],
		"N41E": [["NSw41", "R"], ["NSw43", "R"], ["NSw45", "R"], ["NSw47", "R"]],
		"N42E": [["NSw39", "R"], ["NSw41", "N"], ["NSw43", "R"], ["NSw45", "R"], ["NSw47", "R"]],
		"W20E": [["NSw39", "N"], ["NSw41", "N"], ["NSw43", "R"], ["NSw45", "R"], ["NSw47", "R"]]
	},

	"B10": {
		"W11": [["NSw55", "R"], ["NSw45", "N"], ["NSw47", "N"], ["NSw57", "N"]],
		"N32E": [["NSw51", "N"], ["NSw53", "R"], ["NSw55", "N"], ["NSw45", "N"], ["NSw47", "N"], ["NSw57", "N"]],
		"N31E": [["NSw51", "R"], ["NSw53", "R"], ["NSw55", "N"], ["NSw45", "N"], ["NSw47", "N"], ["NSw57", "N"]],
		"N12E": [["NSw53", "N"], ["NSw55", "N"], ["NSw45", "N"], ["NSw47", "N"], ["NSw57", "N"]],
		"N22E": [["NSw43", "N"], ["NSw45", "R"], ["NSw47", "N"], ["NSw57", "N"]],
		"N41E": [["NSw41", "R"], ["NSw43", "R"], ["NSw45", "R"], ["NSw47", "N"], ["NSw57", "N"]],
		"N42E": [["NSw39", "R"], ["NSw41", "N"], ["NSw43", "R"], ["NSw45", "R"], ["NSw47", "N"], ["NSw57", "N"]],
		"W20E": [["NSw39", "N"], ["NSw41", "N"], ["NSw43", "R"], ["NSw45", "R"], ["NSw47", "N"], ["NSw57", "N"]]
	},

	"B20": {
		"W11": [["NSw55", "R"], ["NSw45", "N"], ["NSw47", "N"], ["NSw57", "R"]],
		"N32E": [["NSw51", "N"], ["NSw53", "R"], ["NSw55", "N"], ["NSw45", "N"], ["NSw47", "N"], ["NSw57", "R"]],
		"N31E": [["NSw51", "R"], ["NSw53", "R"], ["NSw55", "N"], ["NSw45", "N"], ["NSw47", "N"], ["NSw57", "R"]],
		"N12E": [["NSw53", "N"], ["NSw55", "N"], ["NSw45", "N"], ["NSw47", "N"], ["NSw57", "R"]],
		"N22E": [["NSw43", "N"], ["NSw45", "N"], ["NSw57", "N"]],
		"N41E": [["NSw41", "R"], ["NSw43", "R"], ["NSw45", "N"], ["NSw57", "N"]],
		"N42E": [["NSw39", "R"], ["NSw41", "N"], ["NSw43", "R"], ["NSw45", "N"], ["NSw57", "N"]],
		"W20E": [["NSw39", "N"], ["NSw41", "N"], ["NSw43", "R"], ["NSw45", "N"], ["NSw57", "N"]]
	}
}


class MyButton(Button):
	def __init__(self, parent, panel, name, images):
		Button.__init__(self, parent, name, images)
		self.panel = panel

	def UpdateBits(self, bx, val):
		Button.UpdateBits(self, bx, val)
		if val == 1:
			self.panel.buttonsSeen.append(self.name)
		else:
			try:
				self.panel.buttonsSeen.remove(self.name)
			except ValueError:
				pass

		if len(self.panel.buttonsSeen) == 2:
			self.panel.ShowRoute()


class NassauNX(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.nassaue = self.parent.GetNodeDialog(NASSAUE)
		self.nassauw = self.parent.GetNodeDialog(NASSAUW)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))
		self.buttonsSeen = []

		self.Buttons = {
			"Nassau West": [
				["T12", [[0, 0]]],
				["N60", [[0, 1]]],
				["N11", [[0, 2]]],
				["N21", [[0, 3]]],
				["W10", [[0, 4]]],
				["N32W", [[0, 5]]],
				["N31W", [[0, 6]]],
				["N12W", [[0, 7]]],
				["N22W", [[1, 0]]],
				["N41W", [[1, 1]]],
				["N42W", [[1, 2]]],
				["W20W", [[1, 3]]],
			],
			"Nassau East": [
				["W11", [[1, 4]]],
				["N32E", [[1, 5]]],
				["N31E", [[1, 6]]],
				["N12E", [[1, 7]]],
				["N22E", [[2, 0]]],
				["N41E", [[2, 1]]],
				["N42E", [[2, 2]]],
				["W20E", [[2, 3]]],
				["R10", [[2, 4]]],
				["B10", [[2, 5]]],
				["B20", [[2, 6]]],
			],
		}

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.OBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = wx.StaticBox(self, wx.ID_ANY, "Buttons")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.VERTICAL)

		for grp, blist in self.Buttons.items():

			gbox = wx.StaticBox(box, wx.ID_ANY, grp)
			gsz = wx.BoxSizer(wx.HORIZONTAL)
			topBorder, otherBorder = gbox.GetBordersForSizer()
			gbsizer = wx.BoxSizer(wx.VERTICAL)
			gbsizer.AddSpacer(topBorder)

			for name, bits in blist:
				hs = MyButton(gbox, self, name, self.images)
				self.widgetMap[tuple(bits[0])] = [hs, 0]

				gsz.Add(hs)
			gbsizer.Add(gsz)
			gbox.SetSizer(gbsizer)

			hsz.Add(gbox)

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

	def NewMessage(self):
		self.buttonsSeen = []

	def ShowRoute(self):
		if not self.parent.PerformTriggeredActionCheck():
			return

		e1 = self.buttonsSeen[0]
		e2 = self.buttonsSeen[1]

		if e1 in eastOuter and e2 in eastInner:
			outer = e1
			inner = e2
			targetNode = self.nassaue
		elif e1 in eastInner and e2 in eastOuter:
			outer = e2
			inner = e1
			targetNode = self.nassaue
		elif e1 in westOuter and e2 in westInner:
			outer = e1
			inner = e2
			targetNode = self.nassauw
		elif e1 in westInner and e2 in westOuter:
			outer = e2
			inner = e1
			targetNode = self.nassauw
		else:
			return

		try:
			commands = NXMap[outer][inner]
		except KeyError:
			return

		for c in commands:
			targetNode.UpdateSwitchPosition(c[0], c[1])

	def Initialize(self):
		for swname in self.SwitchPositions.keys():
			init = self.SwitchPositions[swname]["init"]
			self.SendSwitchPositionValue(swname, init)
