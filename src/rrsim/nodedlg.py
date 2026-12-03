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

		self.HighSignals = []
		self.DwarfSignals = []
		self.SignalIndicators = []
		self.BreakerIndicators = []
		self.SwitchLocks = []
		self.HandSwitchLocks = []
		self.OccupancyIndicators = []
		self.Indicators = []
		self.SwitchPositions = {}
		self.BlockOccupancies = {}
		self.RouteGroups = {}
		self.SignalLevers = {}
		self.Breakers = {}
		self.Toggles = {}
		self.TriggeredActions = {}

		self.obytes = [b'\x00' for _ in range(self.nbytes)]

		self.widgetMap = {}
		self.actionsMap = {}

	def UpdateBits(self, obytes, changedBits):
		# print("update: %s   %s" % (str(obytes), str(changedBits)))
		self.obytes = [b for b in obytes]
		for by, bi, val in changedBits:
			if (by, bi) in self.widgetMap:
				# print("Byte %d bit %d value %d triggers" % (by, bi, val))
				widget, bx = self.widgetMap[(by, bi)]
				widget.UpdateBits(bx, val)
		self.Layout()
		self.Refresh()

		for by, bi, val in changedBits:
			biv = (by, bi, val)
			if biv in self.TriggeredActions:
				print("Value %s triggers %s" % (str(biv), str(self.TriggeredActions[biv])))
				self.parent.PerformTriggeredAction(self.TriggeredActions[biv])

	def PerformAction(self, by, bi, val):
		print("In dlg %s, performing action %d %d %d" % (self.name, by, bi, val))
		print("Action Map: %s" % str(self.actionsMap))
		if (by, bi) in self.actionsMap:
			print("%d %d is in the map" % (by, bi))
			print("Byte %d bit %d value %d triggers" % (by, bi, val))
			widget, bx = self.actionsMap[(by, bi)]
			widget.PerformAction(by, bi, bx, val)
		else:
			print("%d %d is NOT in the map" % (by, bi))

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

	def OnBreaker(self, event):
		cb = event.GetEventObject()
		name = cb.GetLabel()
		occ = 1 if cb.IsChecked() else 0
		self.SendBreakerValue(name, occ)

	def SendBreakerValue(self, name, value):
		occpos = self.Breakers[name][0]
		self.rrbus.SetInputBits(self.address, [occpos[0]], [occpos[1]], [value])

	def OnBlockOccupancy(self, event):
		cb = event.GetEventObject()
		name = cb.GetLabel()
		occ = 1 if cb.IsChecked() else 0
		self.SendBlockOccupancyValue(name, occ)

	def SendBlockOccupancyValue(self, name, value):
		occpos = self.BlockOccupancies[name][0]
		self.rrbus.SetInputBits(self.address, [occpos[0]], [occpos[1]], [value])

	def OnRouteSelection(self, event):
		rg = event.GetEventObject()
		name = rg.GetLabel()
		choice = event.GetInt()
		self.SendRouteSelectionValue(name, choice)

		#  "Y81 West": {"pos": [3, 7], "init": 1},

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

	def OnSignalLever(self, event):
		rb = event.GetEventObject()
		sl = rb.user_data
		slName, slFlags = sl.GetValue()
		self.ShowSignalLeverValue(slName, slFlags)

	def ShowSignalLeverValue(self, slName, slFlags):
		bitPositions = self.SignalLevers[slName]

		lbytes = []
		lbits = []
		lvalues = []

		for bx in range(len(bitPositions)):
			if bitPositions[bx] is None:
				pass
			elif slFlags[bx]:
				lbytes.append(bitPositions[bx][0])
				lbits.append(bitPositions[bx][1])
				lvalues.append(1)
			else:
				lbytes.append(bitPositions[bx][0])
				lbits.append(bitPositions[bx][1])
				lvalues.append(0)

		self.rrbus.SetInputBits(self.address, lbytes, lbits, lvalues)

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

