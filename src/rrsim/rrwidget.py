import wx
import logging


class RRWidget(wx.BoxSizer):
	def __init__(self, parent, name):
		wx.BoxSizer.__init__(self, wx.HORIZONTAL)
		self.parent = parent
		self.name = name

	def PerformAction(self, by, bi, bx, val):
		logging.info("In widget default perform action routine for widget %s using bit %d:%d" % (self.name, by, bi))
		logging.info("bit number %d set to value %d" % (bx, val))


class HighSignal(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images

		self.bits = [0, 0, 0]
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)

		vsz.AddSpacer(10)
		vsz.Add(self.bmp)
		vsz.AddSpacer(10)
		vsz.Add(self.stName)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.ShowValue()

	def ShowValue(self):
		if self.bits == [0, 0, 0]:
			bmp = self.images.loadBmp("signals", "redred")  # stop

		elif self.bits == [0, 0, 1]:
			bmp = self.images.loadBmp("signals", "yellowred")  # approach

		elif self.bits == [0, 1, 0]:
			bmp = self.images.loadBmp("signals", "yellowgreen")  # approach medium

		elif self.bits == [0, 1, 1]:  # clear
			bmp = self.images.loadBmp("signals", "greenred")  # clear

		elif self.bits == [1, 0, 0]:
			bmp = self.images.loadBmp("signals", "redyellow")  # restricting

		elif self.bits == [1, 0, 1]:
			bmp = self.images.loadBmp("signals", "redflashyellow")  # med approach

		elif self.bits == [1, 1, 0]:
			bmp = self.images.loadBmp("signals", "yellowyellow")  # approach slow

		elif self.bits == [1, 1, 1]:
			bmp = self.images.loadBmp("signals", "redgreen")  # medium clear

		else:
			bmp = self.images.loadBmp("signals", "redred")  # stop
			logging.debug("Don't know how to interpret aspect %d %d %d for signal %s - using red over red", self.bits[0], self.bits[1], self.bits[2], self.name)

		self.bmp.SetBitmap(bmp)


class SlowSignal(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images

		self.bits = [0, 0]
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)

		vsz.AddSpacer(10)
		vsz.Add(self.bmp)
		vsz.AddSpacer(10)
		vsz.Add(self.stName)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.ShowValue()

	def ShowValue(self):
		if self.bits == [0, 0]:
			bmp = self.images.loadBmp("signals", "red")  # stop

		elif self.bits == [0, 1]:
			bmp = self.images.loadBmp("signals", "green")  # clear

		elif self.bits == [1, 0]:
			bmp = self.images.loadBmp("signals", "yellow")  # restricting

		elif self.bits == [1, 1]:  # clear
			bmp = self.images.loadBmp("signals", "flashyellow")  # slow approach

		else:
			bmp = self.images.loadBmp("signals", "red")  # stop
			logging.debug("Don't know how to interpret aspect %d %d for signal %s - using red", self.bits[0], self.bits[1], self.name)

		self.bmp.SetBitmap(bmp)


class DwarfSignal(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images

		self.bits = [0]
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)

		vsz.AddSpacer(10)
		vsz.Add(self.bmp)
		vsz.AddSpacer(10)
		vsz.Add(self.stName)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.ShowValue()

	def ShowValue(self):
		if self.bits == [0]:
			bmp = self.images.loadBmp("signals", "red")  # stop

		elif self.bits == [1]:
			bmp = self.images.loadBmp("signals", "yellow")  # approach

		else:
			bmp = self.images.loadBmp("signals", "red")  # stop
			logging.debug("Don't know how to interpret aspect %d for signal %s - using red", self.bits[0], self.name)

		self.bmp.SetBitmap(bmp)


class SignalIndicator(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images

		self.bits = [0, 0, 0]
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)

		vsz.AddSpacer(10)
		vsz.Add(self.bmp)
		vsz.AddSpacer(10)
		vsz.Add(self.stName, 0, wx.ALIGN_CENTER_HORIZONTAL)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.ShowValue()


	def ShowValue(self):
		if self.bits in [[0, 0, 0], [0, 1, 0], [1, 1, 0], [0, 1, 1], [1, 1, 1], [1, 0, 1]]:
			bmp = self.images.loadBmp("siginds", "neutral")

		elif self.bits == [1, 0, 0]:
			bmp = self.images.loadBmp("siginds", "left")

		elif self.bits == [0, 0, 1]:
			bmp = self.images.loadBmp("siginds", "right")

		else:
			bmp = self.images.loadBmp("siginds", "neutral")
			logging.debug("Don't know how to interpret signal indicator bits %d, %d %d for signal %s - using neutral", self.bits[0], self.bits[1], self.bits[2], self.name)

		self.bmp.SetBitmap(bmp)


class BreakerIndicator(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images

		self.bits = [0]
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)

		vsz.AddSpacer(10)
		vsz.Add(self.bmp, 0, wx.ALIGN_CENTER_HORIZONTAL)
		vsz.AddSpacer(10)
		vsz.Add(self.stName)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.ShowValue()

	def ShowValue(self):
		if self.bits == [1]:
			bmp = self.images.loadBmp("breakers", "tripped")

		elif self.bits == [0]:
			bmp = self.images.loadBmp("breakers", "good")

		else:
			bmp = self.images.loadBmp("breakers", "good")
			logging.debug("Don't know how to interpret breaker indicator bits %d for breaker %s - using good", self.bits[0], self.name)

		self.bmp.SetBitmap(bmp)


class Indicator(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images

		self.bits = [0]
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)
		self.showGreen = self.name.startswith("!")

		vsz.AddSpacer(10)
		vsz.Add(self.bmp, 0, wx.ALIGN_CENTER_HORIZONTAL)
		vsz.AddSpacer(10)
		vsz.Add(self.stName)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.ShowValue()

	def ShowValue(self):
		if self.bits == [1]:
			bmp = self.images.loadBmp("indicators", "ongreen" if self.showGreen else "onred")

		elif self.bits == [0]:
			bmp = self.images.loadBmp("indicators", "off")

		else:
			bmp = self.images.loadBmp("indicators", "off")
			logging.debug("Don't know how to interpret indicator bits %d fo %s - using off", self.bits[0], self.name)

		self.bmp.SetBitmap(bmp)


class SwitchLock(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images

		self.bits = [0]
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)

		vsz.AddSpacer(10)
		vsz.Add(self.bmp)
		vsz.AddSpacer(10)
		vsz.Add(self.stName)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.ShowValue()

	def ShowValue(self):
		if self.bits == [1]:
			bmp = self.images.loadBmp("switchlocks", "locked")

		elif self.bits == [0]:
			bmp = self.images.loadBmp("switchlocks", "unlocked")

		else:
			bmp = self.images.loadBmp("switchlocks", "unlocked")
			logging.debug("Don't know how to interpret switch lock bits %d for switch %s - using good", self.bits[0], self.name)

		self.bmp.SetBitmap(bmp)


class SwitchControl(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images

		self.bits = [0, 0]
		self.position = 'N'  # Normal to begin
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)

		vsz.AddSpacer(10)
		vsz.Add(self.bmp)
		vsz.AddSpacer(10)
		vsz.Add(self.stName)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.bits[1-bx] = 0

		self.ShowValue()

	def GetPosition(self):
		return self.position

	def ShowValue(self):
		if self.bits == [0, 0]:
			bmp = self.images.loadBmp("switchcontrols", "neutral")

		elif self.bits == [0, 1]:
			bmp = self.images.loadBmp("switchcontrols", "reverse")
			self.position = 'R'

		elif self.bits == [1, 0]:
			bmp = self.images.loadBmp("switchcontrols", "normal")
			self.position = 'N'

		elif self.bits == [1, 1]:
			bmp = self.images.loadBmp("switchcontrols", "neutral")

		else:
			bmp = self.images.loadBmp("switchcontrols", "neutral")
			logging.debug("Don't know how to interpret switch control bits %d, %d for switch %s - using neutral", self.bits[0],self.bits[1], self.name)

		self.bmp.SetBitmap(bmp)


class Button(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images

		self.bits = [0]
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)

		vsz.AddSpacer(10)
		vsz.Add(self.bmp)
		vsz.AddSpacer(10)
		vsz.Add(self.stName)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.ShowValue()

	def ShowValue(self):
		if self.bits == [0]:
			bmp = self.images.loadBmp("buttons", "off")

		elif self.bits == [1]:
			bmp = self.images.loadBmp("buttons", "on")

		else:
			bmp = self.images.loadBmp("buttons", "off")
			logging.debug("Don't know how to interpret button bits %d for button %s - using neutral", self.bits[0], self.name)

		self.bmp.SetBitmap(bmp)


class OccupancyIndicator(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images

		self.bits = [0]
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)

		vsz.AddSpacer(10)
		vsz.Add(self.bmp)
		vsz.AddSpacer(10)
		vsz.Add(self.stName)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.ShowValue()

	def ShowValue(self):
		if self.bits == [1]:
			bmp = self.images.loadBmp("occupancyinds", "occupied")

		elif self.bits == [0]:
			bmp = self.images.loadBmp("occupancyinds", "empty")

		else:
			bmp = self.images.loadBmp("occupancyinds", "empty")
			logging.debug("Don't know how to interpret occupancy indicator bits %d for %s - using empty", self.bits[0], self.name)

		self.bmp.SetBitmap(bmp)


class StopRelay(RRWidget):
	def __init__(self, parent, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)
		mtBitMap = wx.Bitmap(32, 32)

		self.images = images
		self.inverted = False

		self.bits = [0]
		self.name = name
		self.parent = parent

		self.bmp = wx.StaticBitmap(self.parent, wx.ID_ANY, size=wx.Size(32, 32), bitmap=mtBitMap)
		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)

		vsz.AddSpacer(10)
		vsz.Add(self.bmp)
		vsz.AddSpacer(10)
		vsz.Add(self.stName)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

		self.ShowValue()

	def UpdateBits(self, bx, val):
		self.bits[bx] = 1 if val != 0 else 0
		self.ShowValue()

	def SetInverted(self, flag=True):
		if self.inverted == flag:
			return

		self.inverted = flag
		self.ShowValue()

	def ShowValue(self):
		if self.bits == [1]:
			bmp = self.images.loadBmp("stoprelays", "inactive" if self.inverted else "active")

		elif self.bits == [0]:
			bmp = self.images.loadBmp("stoprelays", "active" if self.inverted else "inactive")

		else:
			bmp = self.images.loadBmp("stoprelays", "active" if self.inverted else "inactive")
			logging.debug("Don't know how to interpret stop relay bits %d for %s - using inactive", self.bits[0], self.name)

		self.bmp.SetBitmap(bmp)


class SwitchPosition(RRWidget):
	def __init__(self, parent, panel, name, images, init):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)

		self.images = images

		self.bits = [1, 0]
		self.name = name
		self.parent = parent
		self.panel = panel

		self.rb = wx.RadioBox(self.parent, wx.ID_ANY, label=name, choices=["Normal", "Reverse"], majorDimension=1, style=wx.RA_SPECIFY_COLS)
		self.rb.SetSelection(init)
		self.parent.Bind(wx.EVT_RADIOBOX, self.panel.OnSwitchPosition, self.rb)

		vsz.AddSpacer(10)
		vsz.Add(self.rb)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

	def SetSwitchPosition(self, position):
		if position == 'R':
			self.bits = [0, 1]
			p = 1
		else:
			self.bits = [1, 0]
			p = 0
		self.rb.SetSelection(p)
		self.panel.SendSwitchPositionValue(self.name, p)

	def PerformAction(self, by, bi, bx, val):
		logging.debug("switch position PA")
		if val == 0:
			return

		if bx == 0:
			self.bits = [1, 0]
		else:
			self.bits = [0, 1]
		self.rb.SetSelection(bx)

		self.panel.SendSwitchPositionValue(self.name, bx)


class BlockOccupancy(RRWidget):
	def __init__(self, parent, panel, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)

		self.images = images

		self.bits = [0]
		self.name = name
		self.parent = parent
		self.panel = panel

		self.cb = wx.CheckBox(self.parent, wx.ID_ANY, name)
		self.parent.Bind(wx.EVT_CHECKBOX, self.panel.OnBlockOccupancy, self.cb)

		vsz.AddSpacer(10)
		vsz.Add(self.cb)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

	def SetOccupied(self, flag):
		if flag:
			self.bits = [1]
		else:
			self.bits = [0]

		self.cb.SetValue(flag)
		self.panel.SendBlockOccupancyValue(self.name, 1 if flag else 0)


class Breaker(RRWidget):
	def __init__(self, parent, panel, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)

		self.images = images

		self.bits = [1]
		self.name = name
		self.parent = parent
		self.panel = panel

		self.cb = wx.CheckBox(self.parent, wx.ID_ANY, name)
		self.cb.SetValue(True)
		self.parent.Bind(wx.EVT_CHECKBOX, self.panel.OnBreaker, self.cb)

		vsz.AddSpacer(10)
		vsz.Add(self.cb)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

	def SetTriggered(self, flag):
		if flag:
			self.bits = [1]
		else:
			self.bits = [0]

		self.cb.SetValue(flag)
		self.panel.SendBreakerValue(self.name, 1 if flag else 0)


class RouteSelection(RRWidget):
	def __init__(self, parent, panel, groupname, names, grpbits, images, init):
		RRWidget.__init__(self, parent, groupname)
		vsz = wx.BoxSizer(wx.VERTICAL)

		self.images = images

		self.bits = [0]
		self.groupname = groupname
		self.names = names
		self.parent = parent
		self.panel = panel
		self.grpbits = grpbits

		self.rb = wx.RadioBox(self.parent, wx.ID_ANY, label=groupname, choices=names, majorDimension=1, style=wx.RA_SPECIFY_COLS)
		self.rb.SetSelection(init)
		self.parent.Bind(wx.EVT_RADIOBOX, self.panel.OnRouteSelection, self.rb)

		vsz.AddSpacer(10)
		vsz.Add(self.rb)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

	def PerformAction(self, by, bi, bx, val):
		if val == 0:
			return

		try:
			ix = self.grpbits.index([by, bi])
		except ValueError:
			logging.debug("%s is not in %s" % ((by, bi), self.grpbits))
			return

		self.rb.SetSelection(ix)

		self.panel.SendRouteSelectionValue(self.groupname, ix)

	def SetSelection(self, index):
		self.rb.SetSelection(index)


class SignalLever(RRWidget):
	def __init__(self, parent, panel, name, images, disabled=None):
		RRWidget.__init__(self, parent, name)
		if disabled is None:
			disabled = []
		vsz = wx.BoxSizer(wx.VERTICAL)

		self.images = images

		self.bits = [0]
		self.name = name
		self.parent = parent
		self.panel = panel

		self.rbleft    = wx.RadioButton(self.parent, wx.ID_ANY, "", style=wx.RB_GROUP)
		self.rbneutral = wx.RadioButton(self.parent, wx.ID_ANY, "")
		self.rbright   = wx.RadioButton(self.parent, wx.ID_ANY, "")
		self.rbleft.user_data = self
		self.rbneutral.user_data = self
		self.rbright.user_data = self
		if 0 in disabled:
			self.rbleft.Enable(False)
		else:
			self.parent.Bind(wx.EVT_RADIOBUTTON, self.panel.OnSignalLever, self.rbleft)
		self.parent.Bind(wx.EVT_RADIOBUTTON, self.panel.OnSignalLever, self.rbneutral)
		if 2 in disabled:
			self.rbright.Enable(False)
		else:
			self.parent.Bind(wx.EVT_RADIOBUTTON, self.panel.OnSignalLever, self.rbright)
		self.rbneutral.SetValue(True)

		vsz.AddSpacer(10)
		hsz = wx.BoxSizer(wx.HORIZONTAL)
		hsz.Add(self.rbleft)
		hsz.Add(self.rbneutral)
		hsz.Add(self.rbright)
		vsz.Add(hsz)

		self.cbCallOn = wx.CheckBox(self.parent, wx.ID_ANY, "")
		self.cbCallOn.user_data = self
		# self.parent.Bind(wx.EVT_CHECKBOX, self.panel.OnSignalLever, self.cbCallOn)
		vsz.AddSpacer(5)
		vsz.Add(self.cbCallOn, 0, wx.ALIGN_CENTER_HORIZONTAL)

		self.stName = wx.StaticText(self.parent, wx.ID_ANY, self.name)
		vsz.AddSpacer(10)
		vsz.Add(self.stName, 0, wx.ALIGN_CENTER_HORIZONTAL)
		vsz.AddSpacer(5)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

	def GetValue(self):
		rvleft = None if not self.rbleft.IsEnabled() else self.rbleft.GetValue()
		rvright = None if not self.rbright.IsEnabled() else self.rbright.GetValue()
		rvCallon = self.cbCallOn.IsChecked()
		return self.name, [rvleft, rvCallon, rvright]

	def SetValue(self, l, co, r):
		if l != 0:
			self.rbleft.SetValue(True)
		elif r != 0:
			self.rbright.SetValue(True)
		else:
			self.rbneutral.SetValue(True)

		self.cbCallOn.SetValue(co != 0)


class HandSwitchLever(RRWidget):
	def __init__(self, parent, panel, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)

		self.images = images

		self.bits = [0]
		self.name = name
		self.parent = parent
		self.panel = panel

		self.cb = wx.CheckBox(self.parent, wx.ID_ANY, name)
		self.parent.Bind(wx.EVT_CHECKBOX, self.panel.OnHandSwitchLever, self.cb)

		vsz.AddSpacer(10)
		vsz.Add(self.cb)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()


class Toggle(RRWidget):
	def __init__(self, parent, panel, name, images):
		RRWidget.__init__(self, parent, name)
		vsz = wx.BoxSizer(wx.VERTICAL)

		self.images = images

		self.bits = [0]
		self.name = name
		self.parent = parent
		self.panel = panel

		self.cb = wx.CheckBox(self.parent, wx.ID_ANY, name)
		self.parent.Bind(wx.EVT_CHECKBOX, self.panel.OnToggle, self.cb)

		vsz.AddSpacer(10)
		vsz.Add(self.cb)
		vsz.AddSpacer(10)

		self.AddSpacer(10)
		self.Add(vsz)
		self.AddSpacer(10)
		self.Layout()

