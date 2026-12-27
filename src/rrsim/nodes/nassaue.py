import wx
import logging

from rrsim.nodedlg import NodeDlg
from rrsim.blocknamemap import BlockNameMap


class NassauE(NodeDlg):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		NodeDlg.__init__(self, parent, rrbus, name, address, nbytes, images)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))

		self.HighSignals = [
			["B20E", [[1, 3], [1, 4], [1, 5]]],
		]

		self.DwarfSignals = [
			["N26RA", [[1, 0]]],
			["N26RB", [[1, 1]]],
			["N28R", [[1, 2]]],
			["N24L", [[1, 6]]],

		]

		self.SlowSignals = [
			["N24RB", [[0, 0], [0, 1]]],
			["N24RC", [[0, 2], [0, 3]]],
			["N26RC", [[0, 4], [0, 5]]],
			["N24RA", [[0, 6], [0, 7]]],
			["N26L", [[1, 7], [2, 0]]],
			["N28L", [[2, 1], [2, 2]]],
		]

		self.SignalIndicators = [
			["N24", [[2, 7], [3, 0], [3, 1]]],
			["N26", [[3, 2], [3, 3], [3, 4]]],
			["N28", [[3, 5], [3, 6], [3, 7]]],
		]

		self.SwitchLocks = [
			["Nassau East 0", [[2, 3]]],
			["Nassau East 1", [[2, 4]]],
			["Nassau East 2", [[2, 5]]],
		]

		self.StopRelays = [
			["B10", [[2, 6]]],
		]

		self.SwitchPositions = {
			"NSw39": {"pos": [[3, 0], [3, 1]], "init": 0},
			"NSw41": {"pos": [[0, 0], [3, 2]], "init": 0},
			"NSw43": {"pos": [[0, 2], [0, 3]], "init": 0},
			"NSw45": {"pos": [[0, 4], [0, 5]], "init": 0},
			"NSw47": {"pos": [[0, 6], [0, 7]], "init": 0},
			"NSw51": {"pos": [[3, 3], [1, 1]], "init": 0},
			"NSw53": {"pos": [[1, 2], [1, 3]], "init": 0},
			"NSw55": {"pos": [[1, 4], [1, 5]], "init": 0},
			"NSw57": {"pos": [[1, 6], [1, 7]], "init": 0},
		}

		self.BlockOccupancies = {
			"N22": [[3, 4]],
			"N41": [[2, 1]],
			"N42": [[2, 2]],
			BlockNameMap["NEOSRH"]: [[3, 5]],
			BlockNameMap["NEOSW"]: [[2, 4]],
			BlockNameMap["NEOSE"]: [[2, 5]],
			"B10.W": [[2, 6]],
			"B10": [[2, 7]],
		}

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(5)

		box = self.OBytesBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.SignalBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		box = self.SignalIndBox()
		vsz.Add(box)
		vsz.AddSpacer(5)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		box = self.SwitchLockBox()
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

		box = self.SwitchPositionBox()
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

	def UpdateSwitchPosition(self, swname, direction):
		bx = 1 if direction == 'R' else 0
		try:
			pos = self.SwitchPositions[swname]["pos"]
		except KeyError:
			logging.error("Unable to determine switch from name: %s" % swname)
			return

		widget, _ = self.actionsMap[tuple(pos[0])]
		widget.PerformAction(0, 0, bx, 1)

	def Initialize(self):
		for swname in self.SwitchPositions.keys():
			init = self.SwitchPositions[swname]["init"]
			self.SendSwitchPositionValue(swname, init)
