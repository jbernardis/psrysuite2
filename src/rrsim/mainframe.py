import json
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
from rrsim.nodes.porta import PortA
from rrsim.listdlg import ListDlg
from rrsim.rrserver import RRServer
from rrsim.trainsdlg import DlgTrains

(UpdateBitsEvent, EVT_UPDATEBITS) = wx.lib.newevent.NewEvent()
(UpdateIBytesEvent, EVT_UPDATEIBYTES) = wx.lib.newevent.NewEvent()

BTNSZ = wx.Size(100, 40)



class Settings:
	def __init__(self):
		self.PerformTriggeredActions = True
		self.AutoConnect = False
		self.Port = None
		self.ServerAddr = "192.168.68.81"
		self.ServerPort = 9000
		"""
		process the command line next and override the settings file with the options seen there
		"""
		try:
			opts, _ = getopt.getopt(sys.argv[1:], "", ["port=", "connect", "notriggers"])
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
		self.Bind(EVT_UPDATEBITS, self.OnUpdateBitsEvent)
		self.Bind(EVT_UPDATEIBYTES, self.OnUpdateIBytesEvent)

		self.dlgTrains = None
		self.dlgExecProgress = None

		self.script = []
		self.idx = 0
		self.scriptErrors = []
		self.ecount = 0
		self.scriptExecutionEnded = False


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
			[PortA, "Port A", PORTA, 9, wx.Point(850, 490)],
		]

		self.settings = Settings()
		self.connected = False

		self.blockMap = {}

		self.rrserver = RRServer()
		self.rrserver.SetServerAddress(self.settings.ServerAddr, self.settings.ServerPort)

		self.record = False

		self.SetBackgroundColour(wx.Colour(171, 171, 171))

		self.nodeMap = {}
		self.nodeNameMap = {}

		self.images = Images(os.path.join(os.getcwd(), "rrsim", "images"))

		bmp = self.images.loadBmp("diagrams", "background")
		self.bkg = wx.StaticBitmap(self, wx.ID_ANY, bitmap=bmp)

		p = serial.tools.list_ports.comports()
		ports = [port.device for port in p]

		self.rrBus = RailroadBus(self)
		self.rrBus.start()

		baseline = 550

		self.bConnect = wx.Button(self.bkg, wx.ID_ANY, "Connect", pos=wx.Point(100, baseline), size=BTNSZ)
		self.Bind(wx.EVT_BUTTON, self.BConnect, self.bConnect)

		self.cbPorts = wx.ComboBox(self.bkg, wx.ID_ANY, ports[0], choices=ports, pos=wx.Point(220, baseline+10))

		self.checkPerformTriggered = wx.CheckBox(self.bkg, wx.ID_ANY, "Perform Triggered Actions", pos=wx.Point(100, baseline+60))
		self.Bind(wx.EVT_CHECKBOX, self.OnPerformTrigger, self.checkPerformTriggered)
		self.checkPerformTriggered.SetValue(self.settings.PerformTriggeredActions)

		stRec = wx.StaticText(self.bkg, wx.ID_ANY, "Recording:", pos=wx.Point(100, baseline+100))
		self.bRecord = wx.Button(self.bkg, wx.ID_ANY, "Start", pos=wx.Point(166, baseline+90), size=BTNSZ)
		self.Bind(wx.EVT_BUTTON, self.OnRecord, self.bRecord)

		self.bRecShow = wx.Button(self.bkg, wx.ID_ANY, "Show", pos=wx.Point(266, baseline+90),  size=BTNSZ)
		self.Bind(wx.EVT_BUTTON, self.OnRecShow, self.bRecShow)

		self.bTrains = wx.Button(self.bkg, wx.ID_ANY, "Trains", pos=wx.Point(30, 30), size=BTNSZ)
		self.Bind(wx.EVT_BUTTON, self.OnBTrains, self.bTrains)

		self.buttons = [self.bTrains]

		for nclass, name, address, nbytes, loc in self.nodes:
			dlg = nclass(self, self.rrBus, name, address, nbytes, self.images)
			self.nodeMap[address] = dlg
			self.nodeNameMap[name] = dlg

			label = "%s\n0x%02x" % (name, address)
			btn = wx.Button(self.bkg, wx.ID_ANY, label, pos=loc, size=BTNSZ)
			self.Bind(wx.EVT_BUTTON, lambda event, addr=address: self.OnBNode(event, addr), btn)
			self.buttons.append(btn)

		self.SetUpMenu()

		self.EnableButtons(False)

		if self.settings.AutoConnect:
			if self.settings.Port is None or self.settings.Port not in ports:
				dlg = wx.MessageDialog(self, "Unable to open port %s" % self.settings.Port, "Error", wx.OK | wx.ICON_ERROR)
				dlg.ShowModal()
				dlg.Destroy()
			else:
				self.cbPorts.SetValue(self.settings.Port)
				self.DoConnect(self.settings.Port)

		self.dlgRecord = ListDlg(self, "Recorded Script", self.ScriptHide)
		self.dlgRecord.Hide()

		self.CreateTrainsDlg()

	def SetUpMenu(self):
		self.CreateStatusBar()
		menuBar = wx.MenuBar()

		menu1 = wx.Menu()
		mi1 = menu1.Append(wx.ID_ANY, "Open")
		menu1.AppendSeparator()
		mi2 = menu1.Append(wx.ID_ANY, "Exit")
		self.Bind(wx.EVT_MENU, self.OnMenuOpen, mi1)
		self.Bind(wx.EVT_MENU, self.OnClose, mi2)

		menuBar.Append(menu1, "File")

		for ml in [self.NodeMenu(), self.SignalMenu(), self.TurnoutMenu(), self.BlockMenu(),
						self.BreakerMenu(), self.StopRelayMenu(), self.HandSwitchMenu()]:
			for menu, label in ml:
				menuBar.Append(menu, label)

		self.SetMenuBar(menuBar)

	def NodeMenu(self):
		menuNode = wx.Menu()
		for nd in sorted(list(self.nodeNameMap.keys())):
			dlg = self.nodeNameMap[nd]
			mi = menuNode.Append(wx.ID_ANY, "%s (0x%02x)" % (nd, dlg.Address()))
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		return [[menuNode, "Nodes"]]

	def StopRelayMenu(self):
		allrelays = []
		for nd in sorted(list(self.nodeNameMap.keys())):
			dlg = self.nodeNameMap[nd]
			srs = dlg.GetStopRelays()
			r = [[rn, dlg] for rn in srs]
			allrelays.extend(r)

		allrelays.sort(key=lambda row: row[0])
		menuRelays = wx.Menu()
		menuLetter = None
		firstletter = None
		for bn, dlg in allrelays:
			if firstletter != bn[0]:
				if firstletter is not None:
					menuRelays.Append(wx.ID_ANY, firstletter, menuLetter)

				firstletter = bn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, bn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuRelays.Append(wx.ID_ANY, firstletter, menuLetter)

		return [[menuRelays, "Stop Relays"]]

	def SignalMenu(self):
		subMenus = []
		allsigs = []
		allinds = []
		alllevers = []
		for nd in sorted(list(self.nodeNameMap.keys())):
			dlg = self.nodeNameMap[nd]
			sigs, siginds, siglevers = dlg.GetSignals()
			s = [[sn, dlg] for sn in sigs]
			allsigs.extend(s)
			i = [[sn, dlg] for sn in siginds]
			allinds.extend(i)
			i = [[sn, dlg] for sn in siglevers]
			alllevers.extend(i)

		allsigs.sort(key=lambda row: row[0])
		menuSigs = wx.Menu()
		menuLetter = None
		firstletter = None
		for sn, dlg in allsigs:
			if firstletter != sn[0]:
				if firstletter is not None:
					menuSigs.Append(wx.ID_ANY, firstletter, menuLetter)

				firstletter = sn[0]
				menuLetter = wx.Menu()
			mi = menuLetter.Append(wx.ID_ANY, sn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuSigs.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuSigs, "Signals"])

		allinds.sort(key=lambda row: row[0])
		menuSigInds = wx.Menu()
		menuLetter = None
		firstletter = None
		for sn, dlg in allinds:
			if firstletter != sn[0]:
				if firstletter is not None:
					menuSigInds.Append(wx.ID_ANY, firstletter, menuLetter)

				firstletter = sn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, sn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuSigInds.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuSigInds, "Indicators"])

		alllevers.sort(key=lambda row: row[0])
		menuSigLevers = wx.Menu()
		menuLetter = None
		firstletter = None
		for sn, dlg in allinds:
			if firstletter != sn[0]:
				if firstletter is not None:
					menuSigLevers.Append(wx.ID_ANY, firstletter, menuLetter)

				firstletter = sn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, sn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuSigLevers.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuSigLevers, "Levers"])

		m = wx.Menu()
		for sm, lbl in subMenus:
			m.Append(wx.ID_ANY, lbl, sm)

		return [[m, "Signals"]]

	def TurnoutMenu(self):
		alltpos = []
		alltctl = []
		alltlocks = []
		for nd in sorted(list(self.nodeNameMap.keys())):
			dlg = self.nodeNameMap[nd]
			tctl, tpos, tlock = dlg.GetTurnouts()

			t = [[tn, dlg] for tn in tpos]
			alltpos.extend(t)
			t = [[tn, dlg] for tn in tctl]
			alltctl.extend(t)
			t = [[tn, dlg] for tn in tlock]
			alltlocks.extend(t)

		alltctl.sort(key=lambda row: row[0])
		menuToCtl = wx.Menu()
		menuLetter = None
		firstletter = None
		for sn, dlg in alltctl:
			if firstletter != sn[0]:
				if firstletter is not None:
					menuToCtl.Append(wx.ID_ANY, firstletter, menuLetter)

				firstletter = sn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, sn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		subMenus = []
		if menuLetter is not None:
			menuToCtl.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuToCtl, "Controls"])

		alltpos.sort(key=lambda row: row[0])
		menuToPos = wx.Menu()
		menuLetter = None
		firstletter = None

		for sn, dlg in alltpos:
			if firstletter != sn[0]:
				if firstletter is not None:
					menuToPos.Append(wx.ID_ANY, firstletter, menuLetter)
				firstletter = sn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, sn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuToPos.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuToPos, "Position"])

		alltlocks.sort(key=lambda row: row[0])
		menuToLock = wx.Menu()
		menuLetter = None
		firstletter = None

		for sn, dlg in alltlocks:
			if firstletter != sn[0]:
				if firstletter is not None:
					menuToLock.Append(wx.ID_ANY, firstletter, menuLetter)
				firstletter = sn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, sn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuToLock.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuToLock, "Locks"])

		m = wx.Menu()
		for sm, lbl in subMenus:
			m.Append(wx.ID_ANY, lbl, sm)

		return [[m, "Turnouts"]]

	def BlockMenu(self):
		allblks = []
		allinds = []
		self.blockMap = {}
		for nd in sorted(list(self.nodeNameMap.keys())):
			dlg = self.nodeNameMap[nd]
			blks, inds = dlg.GetBlocks()
			b = [[bn, dlg] for bn in blks]
			allblks.extend(b)
			i = [[bn, dlg] for bn in inds]
			allinds.extend(i)
			self.blockMap.update({bn: dlg for bn in blks})

		allblks.sort(key=lambda row: row[0])
		menuBlks = wx.Menu()
		menuLetter = None
		firstletter = None
		for bn, dlg in allblks:
			if firstletter != bn[0]:
				if firstletter is not None:
					menuBlks.Append(wx.ID_ANY, firstletter, menuLetter)

				firstletter = bn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, bn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		subMenus = []
		if menuLetter is not None:
			menuBlks.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuBlks, "Blocks"])

		allinds.sort(key=lambda row: row[0])
		menuInds = wx.Menu()
		menuLetter = None
		firstletter = None

		for bn, dlg in allinds:
			if firstletter != bn[0]:
				if firstletter is not None:
					menuInds.Append(wx.ID_ANY, firstletter, menuLetter)
				firstletter = bn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, bn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuInds.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuInds, "Indicators"])

		m = wx.Menu()
		for sm, lbl in subMenus:
			m.Append(wx.ID_ANY, lbl, sm)

		return [[m, "Blocks"]]

	def HandSwitchMenu(self):
		subMenus = []

		alllevers = []
		alllocks = []
		allinds = []
		allrinds = []
		for nd in sorted(list(self.nodeNameMap.keys())):
			dlg = self.nodeNameMap[nd]
			levers, locks, inds, revinds = dlg.GetHandSwitches()
			l = [[ln, dlg] for ln in levers]
			alllevers.extend(l)
			l = [[ln, dlg] for ln in locks]
			alllocks.extend(l)
			i = [[indn, dlg] for indn in inds]
			allinds.extend(i)
			i = [[indn, dlg] for indn in revinds]
			allrinds.extend(i)

		alllevers.sort(key=lambda row: row[0])
		menuLevers = wx.Menu()
		menuLetter = None
		firstletter = None
		for bn, dlg in alllevers:
			if firstletter != bn[0]:
				if firstletter is not None:
					menuLevers.Append(wx.ID_ANY, firstletter, menuLetter)

				firstletter = bn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, bn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuLevers.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuLevers, "Levers"])

		alllocks.sort(key=lambda row: row[0])
		menuLocks = wx.Menu()
		menuLetter = None
		firstletter = None

		for bn, dlg in alllocks:
			if firstletter != bn[0]:
				if firstletter is not None:
					menuLocks.Append(wx.ID_ANY, firstletter, menuLetter)
				firstletter = bn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, bn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuLocks.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuLocks, "Locks"])

		allinds.sort(key=lambda row: row[0][1:] if row[0][0] == '!' else row[0])
		menuInds = wx.Menu()
		menuLetter = None
		firstletter = None

		for bn, dlg in allinds:
			checkletter = bn[1] if bn[0] == "!" else bn[0]
			if firstletter != checkletter:
				if firstletter is not None:
					menuInds.Append(wx.ID_ANY, firstletter, menuLetter)
				firstletter = checkletter
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, bn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuInds.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuInds, "Indicators"])

		allrinds.sort(key=lambda row: row[0])
		menuRevInds = wx.Menu()
		menuLetter = None
		firstletter = None

		for bn, dlg in allrinds:
			if firstletter != bn[0]:
				if firstletter is not None:
					menuRevInds.Append(wx.ID_ANY, firstletter, menuLetter)
				firstletter = bn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, bn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuRevInds.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuRevInds, "Reversed Indicators"])

		m = wx.Menu()
		for sm, lbl in subMenus:
			m.Append(wx.ID_ANY, lbl, sm)

		return [[m, "Hand Switches"]]

	def BreakerMenu(self):
		allbrkrs = []
		allinds = []
		for nd in sorted(list(self.nodeNameMap.keys())):
			dlg = self.nodeNameMap[nd]
			brkrs, inds = dlg.GetBreakers()
			b = [[bn, dlg] for bn in brkrs]
			allbrkrs.extend(b)
			i = [[bn, dlg] for bn in inds]
			allinds.extend(i)

		allbrkrs.sort(key=lambda row: row[0])
		menuBrkrs = wx.Menu()
		menuLetter = None
		firstletter = None
		for bn, dlg in allbrkrs:
			if firstletter != bn[0]:
				if firstletter is not None:
					menuBrkrs.Append(wx.ID_ANY, firstletter, menuLetter)

				firstletter = bn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, bn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		subMenus = []
		if menuLetter is not None:
			menuBrkrs.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuBrkrs, "Breakers"])

		allinds.sort(key=lambda row: row[0])
		menuInds = wx.Menu()
		menuLetter = None
		firstletter = None

		for bn, dlg in allinds:
			if firstletter != bn[0]:
				if firstletter is not None:
					menuInds.Append(wx.ID_ANY, firstletter, menuLetter)
				firstletter = bn[0]
				menuLetter = wx.Menu()

			mi = menuLetter.Append(wx.ID_ANY, bn)
			self.Bind(wx.EVT_MENU, lambda event, ndlg=dlg: self.OnMenuNode(event, ndlg), mi)

		if menuLetter is not None:
			menuInds.Append(wx.ID_ANY, firstletter, menuLetter)
			subMenus.append([menuInds, "Indicators"])

		m = wx.Menu()
		for sm, lbl in subMenus:
			m.Append(wx.ID_ANY, lbl, sm)

		return [[m, "Breakers"]]

	def OnMenuNode(self, event, dlg):
		dlg.Show()
		dlg.Raise()

	def ExecuteScript(self, sname, sdata):
		self.script = [s for s in sdata]
		self.ecount = 0
		self.scriptExecutionEnded = False
		self.dlgExecProgress = ListDlg(self, "Script Execution: %s" % sname, self.HideExec, hidebuttons=True)
		self.dlgExecProgress.Show()
		self.ExecuteScriptAtLine(0)

	def HideExec(self):
		if self.scriptExecutionEnded:
			self.dlgExecProgress.Destroy()

	def ExecuteScriptAtLine(self, idx):
		lastNode = None
		nd = None
		self.idx = idx
		while self.idx < len(self.script):
			scrline = self.script[self.idx]
			self.idx += 1
			self.dlgExecProgress.AddItem("%2d:%s" % (self.idx, scrline.strip()))

			c = scrline.strip()
			if len(c) == 0:  # skip blank lines
				continue

			if c.startswith("#"):  # skip comments
				continue

			terms = c.strip().split(":")
			if len(terms) < 2:
				self.ecount += 1
				self.dlgExecProgress.AddItem("  ***** Unable to parse line")
				continue

			cmd = terms[0]
			if cmd == "delay":
				try:
					millis = int(terms[1])
				except ValueError:
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to parse delay value - using 5000")
					millis = 5000

				wx.CallLater(millis, self.ExecuteScriptAtLine, self.idx)
				return

			nn, cmd = terms[0:2]
			if nn != lastNode:
				lastNode = nn
				nd = self.nodeNameMap.get(nn, None)
			if nd is None:
				self.ecount += 1
				self.dlgExecProgress.AddItem("  ***** Unknown node")
				lastNode = None
				continue

			if cmd == "turnout":
				try:
					sname = terms[2]
					spos = terms[3]
				except IndexError:
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to parse")
					continue
				if not nd.SetSwitchPosition(sname, spos):
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to set position of %s:%s to %s" % (nn, sname, spos))

			elif cmd == "occupy":
				try:
					bname = terms[2]
					bflag = terms[3] == "1"
				except IndexError:
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to parse")
					continue
				if not nd.SetOccupancy(bname, bflag):
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to set occupancy of %s:%s to %s" % (nn, bname, bflag))

			elif cmd == "breaker":
				try:
					bname = terms[2]
					bflag = terms[3] == "1"
				except IndexError:
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to parse")
					continue
				if not nd.SetBreakerTriggered(bname, bflag):
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to set breaker %s:%s state to %s" % (nn, bname, bflag))

			elif cmd == "route":
				try:
					gname = terms[2]
					rname = terms[3]
				except IndexError:
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to parse")
					continue
				if not nd.SetRoute(gname, rname):
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to set group %s to route %s" % (gname, rname))

			elif cmd == "siglever":
				try:
					lname = terms[2]
					position = terms[3]
					callon = terms[4]
				except IndexError:
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to parse")
					continue
				if not nd.SetSignalLever(lname, position, callon):
					self.ecount += 1
					self.dlgExecProgress.AddItem("  ***** Unable to set signal lever %s to %s:%s" % (lname, position, callon))

			else:
				self.ecount += 1
				self.dlgExecProgress.AddItem("Unknown command")

		self.dlgExecProgress.AddItem("")
		if self.ecount > 0:
			self.dlgExecProgress.AddItem("Script execution ended with %d errors" % self.ecount)
		else:
			self.dlgExecProgress.AddItem("Script execution completed successfully")

		self.dlgExecProgress.Raise()
		self.scriptExecutionEnded = True

	def OnMenuOpen(self, evt):
		if not self.connected:
			dlg = wx.MessageDialog(self, "Connect before opening scripts", "Not Connected", wx.OK | wx.ICON_ERROR)
			dlg.ShowModal()
			dlg.Destroy()
			return

		wildcard = "All files (*.*)|*.*"
		path = None
		dlg = wx.FileDialog(self,
			message="Choose a script file",
			defaultDir=os.path.join(os.getcwd(), "rrsim", "scripts"),
			defaultFile="",
			wildcard=wildcard,
			style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST)

		rc = dlg.ShowModal()
		path = ""
		if rc == wx.ID_OK:
			path = dlg.GetPath()

		dlg.Destroy()
		if rc != wx.ID_OK:
			return

		with open(path, "r") as f:
			lines = f.readlines()

		self.ExecuteScript(os.path.basename(path), lines)

	def Record(self, cmd):
		if not self.record:
			return

		self.dlgRecord.AddItem(cmd)

	def CreateTrainsDlg(self):
		self.dlgTrains = DlgTrains(self, self.rrserver, self.TrainsDlgCloser)
		self.dlgTrains.Hide()

	def OnBTrains(self, _):
		if self.dlgTrains.DoRefresh():
			self.dlgTrains.Raise()
			self.dlgTrains.Show()
		else:
			dlg = wx.MessageDialog(self, "No Train Data Returned.\nIs the server running?", "Error", style=wx.OK|wx.ICON_INFORMATION)
			dlg.ShowModal()
			dlg.Destroy()

	def TrainsDlgCloser(self):
		self.dlgTrains.Hide()

	def OccupyBlock(self, blknm, flag=True):
		print("in main occupyblock %s, %s" % (blknm, flag))
		dlg = self.blockMap.get(blknm, None)
		if dlg is None:
			print("Unable to determine dialog from block: %s" % blknm)
			return

		dlg.OccupyBlock(blknm, flag)

	def OnRecord(self, _):
		if self.record:
			self.record = False
			self.bRecord.SetLabel("Start")
		else:
			self.record = True
			self.bRecord.SetLabel("Stop")

		if self.record:
			self.dlgRecord.Raise()
			self.dlgRecord.Show()
			self.bRecShow.SetLabel("Hide")

	def OnRecShow(self, _):
		self.ScriptHide()

	def ScriptHide(self):
		if self.dlgRecord.IsShown():
			self.dlgRecord.Hide()
			self.bRecShow.SetLabel("Show")
		else:
			self.dlgRecord.Raise()
			self.dlgRecord.Show()
			self.bRecShow.SetLabel("Hide")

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
		evt = UpdateBitsEvent(data=cmd)
		wx.QueueEvent(self, evt)

	def UpdateInputBytes(self, cmd):  #  thread context
		evt = UpdateIBytesEvent(data=cmd)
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

	def OnUpdateBitsEvent(self, event):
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
		# print("changed bits for address %s = %s" % (addr, str(chg)))
		# print("Bytes: ", end="")
		# for b in obytes:
		# 	print("%02x " % int.from_bytes(b), end="")
		# print("")
		node.UpdateBits(obytes, chg)

	def OnUpdateIBytesEvent(self, event):
		try:
			addr = event.data["updateibytes"]["address"]
		except (KeyError, IndexError):
			addr = None
		if addr is None:
			return
		if addr not in self.nodeMap:
			return

		node = self.nodeMap[addr]
		# print("Update Input Bytes for address 0x%x" % addr)
		# print("%s" % str(event.data["updateibytes"]["ibytes"]))
		ibytes = event.data["updateibytes"]["ibytes"]
		node.UpdateIBytes(ibytes)

	def HideDialogs(self):
		for dlg in self.nodeMap.values():
			try:
				dlg.Hide()
			except Exception as e:
				logging.debug("Exception %s when trying to hide Dialogs" % str(e))

	def DestroyDialogs(self):
		for dlg in self.nodeMap.values():
			try:
				dlg.Destroy()
			except Exception as e:
				logging.debug("Exception %s when trying to destroy Dialogs" % str(e))

	def OnClose(self, evt):
		if  self.dlgRecord.HasData():
			dlg = wx.MessageDialog(self, "Unsaved Script.\nPress Yes to proceed\nor No to cancel",
								"Exit without saving script?",
								wx.YES_NO | wx.NO_DEFAULT | wx.ICON_WARNING)
			rc = dlg.ShowModal()
			dlg.Destroy()
			if rc == wx.ID_NO:
				evt.Veto()
				return

		try:
			self.rrBus.kill()
		except Exception as e:
			logging.debug("Exception %s when trying to kill bus IO thread" % str(e))

		self.DestroyDialogs()
		self.dlgRecord.Destroy()
		self.Destroy()
