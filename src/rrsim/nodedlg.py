import wx

# district node addresses
YARD      = 0x11
KALE      = 0x12
EASTJCT   = 0x13
CORNELL   = 0x14
YARDSW    = 0x15
PARSONS   = 0x21
PORTA     = 0x22
PORTB     = 0x23
LATHAM    = 0x31
CARLTON   = 0x32
DELL      = 0x41
FOSS      = 0x42
HYDEJCT   = 0x51
HYDE      = 0x52
SHORE     = 0x61
KRULISH   = 0x71
NASSAUW   = 0x72
NASSAUE   = 0x73
NASSAUNX  = 0x74
BANK      = 0x81
CLIVEDEN  = 0x91
GREENMTN  = 0x92
CLIFF     = 0x93
SHEFFIELD = 0x95

#  stopping block H30 operates inverted from all others because this relay is also used to power down the block
invertedStopRelays = ["H30"]

from rrsim.rrwidget import HighSignal, SlowSignal, DwarfSignal, OccupancyIndicator, SwitchLock, SwitchControl, \
	StopRelay, BreakerIndicator, Indicator, SwitchPosition, Breaker, BlockOccupancy, SignalIndicator, Toggle, \
	SignalLever, RouteSelection, Button, HandSwitchLever

from rrsim.coloredpanel import ColoredPanel


def ToOBits(b):
	return "{:08b}".format(b)[::-1]


def ToIBits(b):
	return "{:08b}".format(b)


class NodeDlg(wx.Dialog):
	def __init__(self, parent, rrbus, name, address, nbytes, images):
		wx.Dialog.__init__(self, parent, wx.ID_ANY, "", size=wx.Size(400, 400))
		self.parent = parent
		self.rrbus = rrbus
		self.name = name
		self.address = address
		self.images = images
		self.nbytes = nbytes

		self.SetTitle("%s (0x%02x)" % (name, address))
		self.Bind(wx.EVT_CLOSE, self.onClose)

		self.SetBackgroundColour(wx.Colour(196, 196, 196))
		self.tcOBytesValues = None
		self.tcIBytesValues = None

		self.HighSignals = []
		self.DwarfSignals = []
		self.SlowSignals = []
		self.SignalIndicators = []
		self.BreakerIndicators = []
		self.SwitchLocks = []
		self.SwitchControls = []
		self.HandSwitchLocks = []
		self.HandSwitchIndicators = []
		self.HandSwitchReversedIndicators = []
		self.OccupancyIndicators = []
		self.StopRelays = []
		self.Indicators = []
		self.Buttons = {}
		self.SwitchPositions = {}
		self.BlockOccupancies = {}
		self.RouteGroups = {}
		self.SignalLevers = {}
		self.Breakers = {}
		self.Toggles = {}
		self.HandSwitchLevers = {}
		self.TriggeredActions = {}

		self.obytes = [b'\x00' for _ in range(self.nbytes)]

		self.widgetMap = {}
		self.actionsMap = {}
		self.RouteGroupWidgetMap = {}
		self.SwitchPositionsWidgetMap = {}
		self.BlockOccupancyWidgetMap = {}
		self.BreakerWidgetMap = {}
		self.SigLeverWidgetMap = {}

	def Address(self):
		return self.address

	def Name(self):
		return self.name

	def Record(self, cmd):
		self.parent.Record(self.name + ":" + cmd)

	def GetSignals(self):
		signals = []
		siginds = []
		siglevers = []

		for name in [s[0] for s in self.HighSignals]:
			signals.append(name)
		for name in [s[0] for s in self.SlowSignals]:
			signals.append(name)
		for name in [s[0] for s in self.DwarfSignals]:
			signals.append(name)

		signals.sort()

		for name in [s[0] for s in self.SignalIndicators]:
			siginds.append(name)
		siginds.sort()

		for name in [s[0] for s in self.SignalLevers]:
			siglevers.append(name)
		siglevers.sort()

		return signals, siginds, siglevers

	def SignalBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Signals")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		signals = {}

		for name, bits in self.HighSignals:
			hs = HighSignal(box, name, self.images)
			for bx in range(len(bits)):
				self.widgetMap[tuple(bits[bx])] = [hs, bx]

			signals[name] = hs

		for name, bits in self.SlowSignals:
			hs = SlowSignal(box, name, self.images)
			for bx in range(len(bits)):
				self.widgetMap[tuple(bits[bx])] = [hs, bx]

			signals[name] = hs

		for name, bits in self.DwarfSignals:
			hs = DwarfSignal(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			signals[name] = hs

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		for n in sorted(signals.keys()):
			hsz.Add(signals[n])
		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def OccupancyIndBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Occupancy Indicators")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.OccupancyIndicators:
			hs = OccupancyIndicator(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def HandSwitchLockBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Hand Switch Locks")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.HandSwitchLocks:
			hs = SwitchLock(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def HandSwitchRevIndBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Hand Switch Reversed Indicator")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.HandSwitchReversedIndicators:
			hs = Indicator(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def GetHandSwitches(self):
		levers = []
		inds = []
		revinds = []
		locks = []

		for name in [s[0] for s in self.HandSwitchLocks]:
			locks.append(name)
		locks.sort()

		for name in [s[0] for s in self.HandSwitchIndicators]:
			inds.append(name)
		inds.sort()

		for name in [s[0] for s in self.HandSwitchReversedIndicators]:
			revinds.append(name)
		revinds.sort()

		levers = sorted(list(self.HandSwitchLevers.keys()))
		return levers, locks, inds, revinds

	def HandSwitchIndicatorBox(self, lbl=None):
		box = wx.StaticBox(self, wx.ID_ANY, "Hand Switch Indicators" if lbl is None else lbl)
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.HandSwitchIndicators:
			hs = Indicator(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def HandSwitchLeverBox(self, lbl=None):
		box = wx.StaticBox(self, wx.ID_ANY, "Hand Switch Levers" if lbl is None else lbl)
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for slnm in self.HandSwitchLevers.keys():
			sl = HandSwitchLever(box, self, slnm, self.images)
			hsz.Add(sl)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def SwitchControlBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Turnout Controls")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.SwitchControls:
			hs = SwitchControl(box, name, self.images)
			for bx in range(2):
				self.widgetMap[tuple(bits[bx])] = [hs, bx]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def GetTurnouts(self):
		positions = []
		controls = []
		locks = []

		for name in [s[0] for s in self.SwitchControls]:
			controls.append(name)
		controls.sort()

		for name in [s[0] for s in self.SwitchLocks]:
			locks.append(name)
		locks.sort()

		positions = sorted(list(self.SwitchPositions.keys()))
		return controls, positions, locks

	def StopRelayBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Stop Relays")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.StopRelays:
			hs = StopRelay(box, name, self.images)
			if name in invertedStopRelays:
				hs.SetInverted(True)

			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def GetStopRelays(self):
		relays = []
		for name in [s[0] for s in self.StopRelays]:
			relays.append(name)
		relays.sort()

		return relays

	def SignalIndBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Signal Indicators")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.SignalIndicators:
			hs = SignalIndicator(box, name, self.images)
			for bx in range(3):
				if bits[bx] is not None:
					self.widgetMap[tuple(bits[bx])] = [hs, bx]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def BreakerIndBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Breaker Indicators")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.BreakerIndicators:
			hs = BreakerIndicator(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def GetBreakers(self):
		inds = []
		for name in [s[0] for s in self.BreakerIndicators]:
			inds.append(name)
		inds.sort()

		brkrs = sorted(list(self.Breakers.keys()))
		return brkrs, inds

	def IndicatorBox(self, lbl=None):
		box = wx.StaticBox(self, wx.ID_ANY, "Indicators" if lbl is None else lbl)
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.Indicators:
			hs = Indicator(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def SwitchLockBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Turnout Locks")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name, bits in self.SwitchLocks:
			hs = SwitchLock(box, name, self.images)
			self.widgetMap[tuple(bits[0])] = [hs, 0]

			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def SwitchPositionBox(self):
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
			self.SwitchPositionsWidgetMap[name] = hs

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def SetSwitchPosition(self, name, pos):
		w = self.SwitchPositionsWidgetMap.get(name, None)
		if w is None:
			return False

		w.SetSwitchPosition(pos)
		return True

	def RouteSelectionBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Route Selection")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for group, grpinfo in self.RouteGroups.items():
			names = list(grpinfo.keys())
			init = 0
			for grp in grpinfo.values():
				if grp.get("init") == 1:
					break
				init += 1
			else:
				init = 0

			bits = []
			for grp in grpinfo.values():
				bits.append(grp["pos"])

			rs = RouteSelection(box, self, group, names, bits, self.images, init)
			hsz.Add(rs)

			self.RouteGroupWidgetMap[group] = rs

			for name in grpinfo:
				bits = grpinfo[name]["pos"]
				self.actionsMap[tuple(bits)] = [rs, 0]

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def SetRoute(self, gname, rname):
		w = self.RouteGroupWidgetMap.get(gname, None)
		if w is None:
			return False

		grpInfo = self.RouteGroups.get(gname, None)
		if grpInfo is None:
			return False

		rteList = list(grpInfo.keys())
		try:
			ix = rteList.index(rname)
		except ValueError:
			return False

		w.SetSelection(ix)
		self.SendRouteSelectionValue(gname, ix)
		return True

	def BlockOccupancyBox(self, linemax=999):
		box = wx.StaticBox(self, wx.ID_ANY, "Block Occupancy")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		linect = 0
		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name in self.BlockOccupancies.keys():
			hs = BlockOccupancy(box, self, name, self.images)

			hsz.Add(hs)
			linect += 1
			if linect >= linemax:
				linect = 0
				bsizer.Add(hsz)
				hsz = wx.BoxSizer(wx.HORIZONTAL)
			self.BlockOccupancyWidgetMap[name] = hs

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def OccupyBlock(self, blknm, flag):
		print("in occupy block %s-%s for node %s" % (blknm, flag, self.name))
		occ = 1 if flag else 0
		print("Still need to check/uncheck the widget")
		boc = self.BlockOccupancyWidgetMap.get(blknm, None)
		if boc is not None:
			boc.SetOccupied(flag)
		else:
			print("check box not found for block %s" % blknm)
		self.SendBlockOccupancyValue(blknm, occ)
		self.Record("occupy:%s:%d" % (blknm, occ))

	def GetBlocks(self):
		inds = []
		for name in [s[0] for s in self.OccupancyIndicators]:
			inds.append(name)
		inds.sort()

		blks = sorted(list(self.BlockOccupancies.keys()))
		return blks, inds

	def SetOccupancy(self, name, flag):
		w = self.BlockOccupancyWidgetMap.get(name, None)
		if w is None:
			return False

		w.SetOccupied(flag)
		return True

	def ButtonBox(self):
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
				hs = Button(gbox, name, self.images)
				self.widgetMap[tuple(bits[0])] = [hs, 0]

				gsz.Add(hs)
			gbsizer.Add(gsz)
			gbox.SetSizer(gbsizer)

			hsz.Add(gbox)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def BreakerBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Breakers")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)

		for name in self.Breakers:
			hs = Breaker(box, self, name, self.images)

			self.BreakerWidgetMap[name] = hs
			hsz.Add(hs)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def SignalLeverBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Signal Levers")
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		for slnm in self.SignalLevers.keys():
			bits = self.SignalLevers[slnm]
			disabled = []
			for bx in range(len(bits)):
				if bits[bx] is None:
					disabled.append(bx)
			sl = SignalLever(box, self, slnm, self.images, disabled)
			hsz.Add(sl)
			self.SigLeverWidgetMap[slnm] = sl

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def ToggleBox(self, lbl=None):
		box = wx.StaticBox(self, wx.ID_ANY, "Toggles" if lbl is None else lbl)
		topBorder, otherBorder = box.GetBordersForSizer()
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.AddSpacer(topBorder)

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		for slnm in self.Toggles.keys():
			sl = Toggle(box, self, slnm, self.images)
			hsz.Add(sl)

		bsizer.Add(hsz)
		box.SetSizer(bsizer)
		return box

	def NewMessage(self):
		pass

	def UpdateIBytes(self, ibytes):
		if self.tcIBytesValues is not None:
			# bv = ["0x%02x " % int.from_bytes(v, signed=False) for v in ibytes]
			bv = [ToIBits(int.from_bytes(v, signed=False)) for v in ibytes]
			self.tcIBytesValues.SetLabel("  ".join(bv))

	def UpdateBits(self, obytes, changedBits):
		self.obytes = [b for b in obytes]
		self.NewMessage()
		for by, bi, val in changedBits:
			if (by, bi) in self.widgetMap:
				widget, bx = self.widgetMap[(by, bi)]
				widget.UpdateBits(bx, val)

		self.Layout()
		self.Refresh()

		for by, bi, val in changedBits:
			biv = (by, bi, val)
			if biv in self.TriggeredActions:
				self.parent.PerformTriggeredAction(self.TriggeredActions[biv])

		if self.tcOBytesValues is not None:
			#bv = ["0x%02x " % int.from_bytes(v, signed=False) for v in self.obytes]
			bv = [ToOBits(int.from_bytes(v, signed=False)) for v in self.obytes]
			self.tcOBytesValues.SetLabel("  ".join(bv))

	def OBytesBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Output Bytes")
		vsz = wx.StaticBoxSizer(box, wx.VERTICAL)

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		b1 = self.Bar(box, size=wx.Size((15-self.nbytes) * 12, 10), colour=wx.Colour(0, 24, 207))
		b2 = self.Bar(box, size=wx.Size((15-self.nbytes) * 12, 10), colour=wx.Colour(0, 24, 207))

		hsz.AddSpacer(5)
		hsz.Add(b1)
		hsz.AddSpacer(5)
		self.tcOBytesValues = wx.StaticText(box, wx.ID_ANY, "0000 0000   "*self.nbytes)
		hsz.Add(self.tcOBytesValues)
		hsz.Add(b2)

		vsz.AddSpacer(5)
		vsz.Add(hsz)
		return vsz

	def Bar(self, parent, size=wx.Size(200, 10), colour=wx.Colour(255, 0, 255)):
		p = wx.Panel(parent, wx.ID_ANY, size=size)
		psz = wx.BoxSizer(wx.VERTICAL)
		r = ColoredPanel(p, colour)
		psz.Add(r, 1, wx.EXPAND | wx.TOP, 2)
		p.SetSizer(psz)
		return p

	def IBytesBox(self):
		box = wx.StaticBox(self, wx.ID_ANY, "Input Bytes")
		vsz = wx.StaticBoxSizer(box, wx.VERTICAL)

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		b1 = self.Bar(box, size=wx.Size((15-self.nbytes) * 12, 10), colour=wx.Colour(48, 125, 24))
		b2 = self.Bar(box, size=wx.Size((15-self.nbytes) * 12, 10), colour=wx.Colour(48, 125, 24))

		hsz.AddSpacer(5)
		hsz.Add(b1)
		hsz.AddSpacer(5)

		self.tcIBytesValues = wx.StaticText(box, wx.ID_ANY, "0000 0000   "*self.nbytes)
		hsz.Add(self.tcIBytesValues)
		hsz.Add(b2)

		vsz.AddSpacer(5)
		vsz.Add(hsz)
		return vsz

	def PerformAction(self, by, bi, val):
		if (by, bi) in self.actionsMap:
			widget, bx = self.actionsMap[(by, bi)]
			widget.PerformAction(by, bi, bx, val)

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
		self.Record("turnout:%s:%s" % (name, "N" if choice == 0 else "R"))

	def OnBreaker(self, event):
		cb = event.GetEventObject()
		name = cb.GetLabel()
		brk = 1 if cb.IsChecked() else 0
		self.Record("breaker:%s:%d" % (name, brk))
		self.SendBreakerValue(name, brk)

	def SetBreakerTriggered(self, bname, flag):
		w = self.BreakerWidgetMap.get(bname, None)
		if w is None:
			return False

		w.SetTriggered(flag)
		self.SendBreakerValue(bname, flag)
		return True

	def SendBreakerValue(self, name, value):
		occpos = self.Breakers[name][0]
		self.rrbus.SetInputBits(self.address, [occpos[0]], [occpos[1]], [value])

	def OnBlockOccupancy(self, event):
		cb = event.GetEventObject()
		name = cb.GetLabel()
		occ = 1 if cb.IsChecked() else 0
		self.SendBlockOccupancyValue(name, occ)
		self.Record("occupy:%s:%d" % (name, occ))

	def SendBlockOccupancyValue(self, name, value):
		occpos = self.BlockOccupancies[name][0]
		self.rrbus.SetInputBits(self.address, [occpos[0]], [occpos[1]], [value])

	def OnRouteSelection(self, event):
		rg = event.GetEventObject()
		name = rg.GetLabel()
		choice = event.GetInt()
		self.SendRouteSelectionValue(name, choice)

	def SendRouteSelectionValue(self, name, choice):
		lbytes = []
		lbits = []
		lvalues = []
		groupInfo = self.RouteGroups[name]
		routeName = list(groupInfo.keys())[choice]
		for rtnm, info in groupInfo.items():
			pos = info["pos"]
			lbytes.append(pos[0])
			lbits.append(pos[1])
			lvalues.append(1 if rtnm == routeName else 0)

		self.rrbus.SetInputBits(self.address, lbytes, lbits, lvalues)
		self.Record("route:%s:%s" % (name, routeName))

	def OnSignalLever(self, event):
		rb = event.GetEventObject()
		sl = rb.user_data
		slName, slFlags = sl.GetValue()
		self.ShowSignalLeverValue(slName, slFlags)

	def SetSignalLever(self, lname, position, callon):
		w = self.SigLeverWidgetMap.get(lname, None)
		if w is None:
			return False

		if position == "L":
			l = True
			r = False
		elif position == "R":
			l = False
			r = True
		else:
			l = False
			r = False

		w.SetValue(l, callon, r)
		self.ShowSignalLeverValue(lname, [l, callon, r])
		return True

	def ShowSignalLeverValue(self, slName, slFlags):
		bitPositions = self.SignalLevers[slName]

		lbytes = []
		lbits = []
		lvalues = []

		for bx in range(len(bitPositions)):
			if bitPositions[bx] is None:
				continue
			elif slFlags[bx]:
				v = 1
			else:
				v = 0
			lbytes.append(bitPositions[bx][0])
			lbits.append(bitPositions[bx][1])
			lvalues.append(v)

		l = slFlags[0]
		co = slFlags[1]
		r = slFlags[2]
		if l:
			position = 'L'
		elif r:
			position = 'R'
		else:
			position = 'N'

		callon = 1 if co else 0

		self.Record("siglever:%s:%s:%d" % (slName, position, callon))

		self.rrbus.SetInputBits(self.address, lbytes, lbits, lvalues)

	def OnHandSwitchLever(self, event):
		cb = event.GetEventObject()
		name = cb.GetLabel()
		toggle = 1 if cb.IsChecked() else 0
		self.SendHandSwitchLeverValue(name, toggle)

	def SendHandSwitchLeverValue(self, name, value):
		togpos = self.HandSwitchLevers[name][0]
		self.rrbus.SetInputBits(self.address, [togpos[0]], [togpos[1]], [value])

	def OnToggle(self, event):
		cb = event.GetEventObject()
		name = cb.GetLabel()
		toggle = 1 if cb.IsChecked() else 0
		self.SendToggleValue(name, toggle)

	def SendToggleValue(self, name, value):
		togpos = self.Toggles[name][0]
		self.rrbus.SetInputBits(self.address, [togpos[0]], [togpos[1]], [value])

	def onClose(self, _):
		self.Hide()

