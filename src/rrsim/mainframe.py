import os
import wx
import wx.lib.newevent

import logging
import serial.tools.list_ports

from rrsim.rrbus import RailroadBus
from rrsim.images import Images

from rrsim.nodes.yard import Yard
from rrsim.nodes.kale import Kale

(UpdateEvent, EVT_UPDATE) = wx.lib.newevent.NewEvent()

BTNSZ = wx.Size(100, 40)


class RRSimFrame(wx.Frame):
	def __init__(self):
		wx.Frame.__init__(self, None, size=wx.Size(1400, 800), style=wx.DEFAULT_FRAME_STYLE)
		self.SetTitle("PSRY Railroad Simulator")
		self.Bind(wx.EVT_CLOSE, self.OnClose)
		self.Bind(EVT_UPDATE, self.OnUpdateEvent)

		self.SetBackgroundColour(wx.Colour(171, 171, 171))

		print(self.GetBackgroundColour())

		self.nodeMap = {}

		self.images = Images(os.path.join(os.getcwd(), "rrsim", "images"))

		bmp = self.images.loadBmp("diagrams", "background")
		self.bkg = wx.StaticBitmap(self, wx.ID_ANY, bitmap=bmp)

		p = serial.tools.list_ports.comports()
		ports = [port.device for port in p]

		self.rrBus = RailroadBus(self)

		self.bConnect = wx.Button(self.bkg, wx.ID_ANY, "Connect", pos=wx.Point(100, 600), size=BTNSZ)
		self.Bind(wx.EVT_BUTTON, self.BConnect, self.bConnect)

		self.cbPorts = wx.ComboBox(self.bkg, wx.ID_ANY, ports[0], choices=ports, pos=wx.Point(220, 610))

		self.dlgYard = Yard(self, self.rrBus, 0x11, self.images)
		self.nodeMap[0x11] = self.dlgYard

		self.bYard = wx.Button(self.bkg, wx.ID_ANY, "Yard\n0x11", pos=wx.Point(100, 300), size=BTNSZ)
		self.Bind(wx.EVT_BUTTON, lambda event, addr=0x11: self.OnBNode(event, addr), self.bYard)

		self.dlgKale = Kale(self, self.rrBus, 0x12, self.images)
		self.nodeMap[0x12] = self.dlgKale

		self.bKale = wx.Button(self.bkg, wx.ID_ANY, "Kale\n0x12", pos=wx.Point(100, 350), size=BTNSZ)
		self.Bind(wx.EVT_BUTTON, lambda event, addr=0x12: self.OnBNode(event, addr), self.bKale)

		self.EnableButtons(False)

	def EnableButtons(self, flag=True):
		self.bYard.Enable(flag)
		self.bKale.Enable(flag)

	def BConnect(self, _):
		self.bConnect.Enable(False)

		self.rrBus.GetValues()

		p = self.cbPorts.GetValue()
		logging.info("port set to %s" % p)

		self.rrBus.SetPort(p)
		self.rrBus.start()

		self.EnableButtons(True)

	def OnBNode(self, evt, addr):
		try:
			dlg = self.nodeMap[addr]
		except KeyError:
			print("Unknown address: %s" % addr)
			return

		dlg.Show()
		dlg.Raise()

	def UpdateBits(self, cmd):  #  thread context
		evt = UpdateEvent(data=cmd)
		wx.QueueEvent(self, evt)

	def OnUpdateEvent(self, event):
		print("UpdateBits: %s" % str(event.data))
		try:
			addr = event.data["updatebits"]["address"]
		except (KeyError, IndexError):
			addr = None
		if addr is None:
			print("unable to extract node address from message")
			return
		if addr not in self.nodeMap:
			print("address %x not yet implemented" % addr)
			return

		node = self.nodeMap[addr]

		obytes = event.data["updatebits"]["obytes"]
		chg = event.data["updatebits"]["bits"]
		node.UpdateBits(obytes, chg)

	def OnClose(self, _):
		try:
			self.rrBus.kill()
		except Exception as e:
			logging.debug("Exception %s when trying to kill bus IO thread" % str(e))

		self.dlgYard.Destroy()
		self.dlgKale.Destroy()

		self.Destroy()
