import os
import sys
import wx
import wx.lib.newevent

import logging
import getopt
import serial.tools.list_ports

from rrsim.rrbus import RailroadBus
from rrsim.images import Images

from rrsim.nodedlg import YARD, KALE, EASTJCT, CORNELL, YARDSW, PARSONS, PORTA, PORTB, LATHAM, CARLTON, DELL, FOSS, \
	HYDEJCT, HYDE, SHORE, KRULISH, NASSAUW, NASSAUE, NASSAUNX, BANK, CLIVEDEN, GREENMTN, CLIFF, SHEFFIELD

from rrsim.nodes.yard import Yard
from rrsim.nodes.kale import Kale
from rrsim.nodes.eastendjct import EastEndJct
from rrsim.nodes.cornell import Cornell
from rrsim.nodes.yardsw import YardSW
from rrsim.nodes.latham import Latham
from rrsim.nodes.carlton import Carlton
from rrsim.nodes.dell import Dell
from rrsim.nodes.foss import Foss
from rrsim.nodes.shore import Shore
from rrsim.nodes.krulish import Krulish
from rrsim.nodes.nassauw import NassauW
from rrsim.nodes.nassaue import NassauE
from rrsim.nodes.nassaunx import NassauNX
from rrsim.nodes.bank import Bank
from rrsim.nodes.cliveden import Cliveden
from rrsim.nodes.greenmtn import GreenMountain
from rrsim.nodes.sheffield import Sheffield
from rrsim.nodes.cliff import Cliff
from rrsim.nodes.hydejct import HydeJct
from rrsim.nodes.hyde import Hyde
from rrsim.nodes.parsonsjct import ParsonsJct
from rrsim.nodes.portb import PortB

(UpdateEvent, EVT_UPDATE) = wx.lib.newevent.NewEvent()

BTNSZ = wx.Size(100, 40)


class Settings:
	def __init__(self):
		self.PerformTriggeredActions = True
		self.AutoConnect = False
		self.Port = None
		"""
		process the command line next and override the settings file with the options seen there
		"""
		try:
			opts, _ = getopt.getopt(sys.argv[1:], "",
			                        ["port=", "connect", "notriggers"])
		except getopt.GetoptError:
			print('Invalid command line arguments - ignoring')
			return

		for opt, val in opts:
			if opt == "--connect":
				self.AutoConnect = True

			elif opt == "--notriggers":
				self.PerformTriggeredActions = False

			elif opt == "--port":
				self.Port = val


class RRSimFrame(wx.Frame):
	def __init__(self):
		wx.Frame.__init__(self, None, size=wx.Size(1400, 800), style=wx.DEFAULT_FRAME_STYLE)
		self.SetTitle("PSRY Railroad Simulator")
		self.Bind(wx.EVT_CLOSE, self.OnClose)
		self.Bind(EVT_UPDATE, self.OnUpdateEvent)

		self.settings = Settings()
		self.connected = False

		self.SetBackgroundColour(wx.Colour(171, 171, 171))

		self.nodeMap = {}

		self.images = Images(os.path.join(os.getcwd(), "rrsim", "images"))

		bmp = self.images.loadBmp("diagrams", "background")
		self.bkg = wx.StaticBitmap(self, wx.ID_ANY, bitmap=bmp)

		p = serial.tools.list_ports.comports()
		ports = [port.device for port in p]

		self.rrBus = RailroadBus(self)
		self.rrBus.start()

		self.bConnect = wx.Button(self.bkg, wx.ID_ANY, "Connect", pos=wx.Point(100, 600), size=BTNSZ)
		self.Bind(wx.EVT_BUTTON, self.BConnect, self.bConnect)

		self.cbPorts = wx.ComboBox(self.bkg, wx.ID_ANY, ports[0], choices=ports, pos=wx.Point(220, 610))

		self.checkPerformTriggered = wx.CheckBox(self.bkg, wx.ID_ANY, "Perform Triggered Actions", pos=wx.Point(100, 660))
		self.Bind(wx.EVT_CHECKBOX, self.OnPerformTrigger, self.checkPerformTriggered)
		self.checkPerformTriggered.SetValue(self.settings.PerformTriggeredActions)

		self.nodes = [
			[Yard, "Yard", YARD, 6, wx.Point(100, 300)],
			[Kale, "Kale", KALE, 3, wx.Point(100, 350)],
			[EastEndJct, "East End Jct", EASTJCT, 2, wx.Point(200, 190)],
			[Cornell, "Cornell Jct", CORNELL, 2, wx.Point(650, 230)],
			[YardSW, "Yard Switch", YARDSW, 5, wx.Point(100, 400)],
			[Latham, "Latham", LATHAM, 5, wx.Point(840, 230)],
			[Carlton, "Carlton", CARLTON, 5, wx.Point(990, 430)],
			[Dell, "Dell", DELL, 4, wx.Point(700, 600)],
			[Foss, "Foss", FOSS, 3, wx.Point(300, 450)],
			[Shore, "Shore", SHORE, 6, wx.Point(500, 210)],
			[Krulish, "Krulish", KRULISH, 3, wx.Point(980, 620)],
			[NassauW, "Nassau West", NASSAUW, 8, wx.Point(630, 490)],
			[NassauE, "Nassau East", NASSAUE, 4, wx.Point(430, 410)],
			[NassauNX, "Nassau Switch", NASSAUNX, 3, wx.Point(590, 390)],
			[Bank, "Bank", BANK, 4, wx.Point(30, 130)],
			[Cliveden, "Cliveden", CLIVEDEN, 4, wx.Point(940, 130)],
			[GreenMountain, "Green Mountain", GREENMTN, 3, wx.Point(1030, 330)],
			[Sheffield, "Sheffield", SHEFFIELD, 4, wx.Point(1130, 380)],
			[Cliff, "Cliff", CLIFF, 8, wx.Point(1090, 150)],
			[HydeJct, "Hyde Jct", HYDEJCT, 3, wx.Point(1080, 60)],
			[Hyde, "Hyde", HYDE, 5, wx.Point(1230, 260)],
			[ParsonsJct, "Parson's Jct", PARSONS, 4, wx.Point(720, 300)],
			[PortB, "Port B", PORTB, 7, wx.Point(890, 340)],
		]

		self.buttons = []

		for nclass, name, address, nbytes, loc in self.nodes:
			dlg = nclass(self, self.rrBus, name, address, nbytes, self.images)
			self.nodeMap[address] = dlg

			label = "%s\n0x%02x" % (name, address)
			btn = wx.Button(self.bkg, wx.ID_ANY, label, pos=loc, size=BTNSZ)
			self.Bind(wx.EVT_BUTTON, lambda event, addr=address: self.OnBNode(event, addr), btn)
			self.buttons.append(btn)

		self.EnableButtons(False)

		if self.settings.AutoConnect:
			if self.settings.Port is None or self.settings.Port not in ports:
				dlg = wx.MessageDialog(self, "Unable to open port %s" % self.settings.Port, "Error", wx.OK | wx.ICON_ERROR)
				dlg.ShowModal()
				dlg.Destroy()
			else:
				self.cbPorts.SetValue(self.settings.Port)
				self.DoConnect(self.settings.Port)

	def EnableButtons(self, flag=True):
		for b in self.buttons:
			b.Enable(flag)

	def OnPerformTrigger(self, event):
		self.settings.PerformTriggeredActions = self.checkPerformTriggered.IsChecked()

	def GetNodeDialog(self, addr):
		return self.nodeMap.get(addr, None)

	def BConnect(self, _):
		p = self.cbPorts.GetValue()
		logging.info("port set to %s" % p)
		self.DoConnect(p)

	def DoConnect(self, port):
		if not self.connected:

			if not self.rrBus.SetPort(port):
				logging.error("Unable to open port %s" % port)
				dlg = wx.MessageDialog(self, "Unable to open port %s" % port, "Error", wx.OK | wx.ICON_ERROR)
				dlg.ShowModal()
				dlg.Destroy()
			else:
				self.bConnect.SetLabel("Disconnect")
				self.EnableButtons(True)
				self.cbPorts.Enable(False)
				self.connected = True
		else:
			self.bConnect.SetLabel("Connect")
			self.rrBus.SetPort(None)
			self.EnableButtons(False)
			self.cbPorts.Enable(True)
			self.HideDialogs()
			self.connected = False

	def OnBNode(self, evt, addr):
		try:
			dlg = self.nodeMap[addr]
		except KeyError:
			return

		dlg.Show()
		dlg.Raise()

	def UpdateBits(self, cmd):  #  thread context
		evt = UpdateEvent(data=cmd)
		wx.QueueEvent(self, evt)

	def PerformTriggeredActionCheck(self):
		return self.settings.PerformTriggeredActions

	def PerformTriggeredAction(self, actions):
		if not self.settings.PerformTriggeredActions:
			return

		for addr, by, bi, val in actions:
			try:
				dlg = self.nodeMap[addr]
			except KeyError:
				logging.error("Skip action %d %d %d because address 0x%x is unknown" % (by, bi, val, addr))
				continue

			dlg.PerformAction(by, bi, val)

	def OnUpdateEvent(self, event):
		try:
			addr = event.data["updatebits"]["address"]
		except (KeyError, IndexError):
			addr = None
		if addr is None:
			return
		if addr not in self.nodeMap:
			return

		node = self.nodeMap[addr]

		obytes = event.data["updatebits"]["obytes"]
		chg = event.data["updatebits"]["bits"]
		node.UpdateBits(obytes, chg)

	def HideDialogs(self):
		for dlg in self.nodeMap.values():
			try:
				dlg.Hide()
			except Exception as e:
				logging.debug("Exception %s when trying to destroy Dialogs" % str(e))

	def DestroyDialogs(self):
		for dlg in self.nodeMap.values():
			try:
				dlg.Destroy()
			except Exception as e:
				logging.debug("Exception %s when trying to destroy Dialogs" % str(e))

	def OnClose(self, _):
		try:
			self.rrBus.kill()
		except Exception as e:
			logging.debug("Exception %s when trying to kill bus IO thread" % str(e))

		self.DestroyDialogs()
		self.Destroy()
