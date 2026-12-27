import wx
import json

from rrsim.blocknamemap import BlockNameMap, SubBlocks

BTNSZ = wx.Size(100, 40)
FORWARD = -1
REVERSE = 0


class DlgTrains(wx.Dialog):
	def __init__(self, parent, rrserver, closer):
		super(DlgTrains, self).__init__(parent, wx.ID_ANY, "Active Trains")
		self.parent = parent
		self.rrserver = rrserver
		self.closer = closer
		self.Bind(wx.EVT_CLOSE, self.OnClose)

		self.selectedTrain = None
		self.activeTrains = {}

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(10)

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		hsz.AddSpacer(10)

		self.tl = TrainListCtrl(self)
		hsz.Add(self.tl, 1, wx.EXPAND)
		self.tl.Bind(wx.EVT_LEFT_DOWN, self.ClickLeft)
		self.tl.Bind(wx.EVT_RIGHT_DOWN, self.ClickRight)
		hsz.AddSpacer(10)
		vsz.Add(hsz)

		vsz.AddSpacer(10)
		hsz = wx.BoxSizer(wx.HORIZONTAL)
		hsz.AddSpacer(20)
		self.bRefresh = wx.Button(self, wx.ID_ANY, "Refresh", size=BTNSZ)
		hsz.Add(self.bRefresh)
		self.Bind(wx.EVT_BUTTON, self.OnBRefresh, self.bRefresh)
		hsz.AddSpacer(50)

		self.bForward = wx.Button(self, wx.ID_ANY, "Forward", size=BTNSZ)
		self.Bind(wx.EVT_BUTTON, self.OnBForward, self.bForward)
		hsz.Add(self.bForward)

		hsz.AddSpacer(10)
		self.bReverse = wx.Button(self, wx.ID_ANY, "Reverse", size=BTNSZ)
		self.Bind(wx.EVT_BUTTON, self.OnBReverse, self.bReverse)
		hsz.Add(self.bReverse)

		hsz.AddSpacer(10)

		self.cbRear = wx.CheckBox(self, wx.ID_ANY, "Bring up Rear", size=BTNSZ)
		hsz.Add(self.cbRear)

		hsz.AddSpacer(10)

		self.cbRearOnly = wx.CheckBox(self, wx.ID_ANY, "Rear Only", size=BTNSZ)
		hsz.Add(self.cbRearOnly)

		vsz.Add(hsz)
		vsz.AddSpacer(10)

		self.SetSizer(vsz)
		self.Layout()
		self.Fit()

		self.EnableButtons()

		wx.CallAfter(self.Initialize)

	def Initialize(self):
		pass # self.DoRefresh()

	def EnableButtons(self):
		en = self.selectedTrain is not None
		self.bForward.Enable(en)
		self.bReverse.Enable(en)

	def DoRefresh(self):
		self.activeTrains = self.rrserver.Get("activetrains", {})
		if len(self.activeTrains) == 0:
			return False

		self.tl.SetData(self.activeTrains)
		return True

		# j = self.rrserver.Get("blockadjacency", {})
		# if j is None:
		# 	dlg = wx.MessageDialog(self, "No Adjacency Data Returned", "NDR", style=wx.OK|wx.ICON_INFORMATION)
		# 	dlg.ShowModal()
		# 	dlg.Destroy()
		# 	self.Destroy()
		# 	return
		#
		# print(json.dumps(j, indent=2))

	def OnBRefresh(self, evt):
		self.DoRefresh()

	def ClickLeft(self, evt):
		pos = evt.GetPosition()
		idxitem = self.tl.HitTest(pos)
		if idxitem == wx.NOT_FOUND:
			evt.Skip()
			return

		idx = idxitem[0]
		oldi = self.tl.GetFirstSelected()
		if oldi == idx:
			self.tl.SetItemState(-1, 0, wx.LIST_STATE_SELECTED)
			self.selectedTrain = None
			self.EnableButtons()
			return

		self.tl.Select(idx)
		trid = self.tl.GetActiveTrain(idx)
		if trid is None:
			evt.Skip()
			return

		self.selectedTrain = trid
		self.EnableButtons()
		evt.Skip()

	def ClickRight(self, evt):
		pos = evt.GetPosition()
		idxitem = self.tl.HitTest(pos)
		if idxitem == wx.NOT_FOUND:
			evt.Skip()
			return

		idx = idxitem[0]
		trid = self.tl.GetActiveTrain(idx)
		if trid is None:
			evt.Skip()
			return

		print("right click on train %s" % trid)
		evt.Skip()

	def OnBForward(self, _):
		self.moveTrain(FORWARD)

	def OnBReverse(self, _):
		self.moveTrain(REVERSE)

	def moveTrain(self, direction):
		rearOnly = self.cbRearOnly.IsChecked()
		bringUpRear = self.cbRear.IsChecked()
		trid = self.selectedTrain
		try:
			bl = self.activeTrains[trid]["blocks"]
		except KeyError:
			dlg = wx.MessageDialog(self, "Unable to determine information for train %s" % trid, "Error", wx.OK|wx.ICON_ERROR)
			dlg.ShowModal()
			dlg.Destroy()
			return

		east = self.activeTrains[self.selectedTrain].get("east", True)  # assume east if unable to determine direction

		try:
			blk = bl[direction]
		except IndexError:
			dlg = wx.MessageDialog(self, "Unable to determine block for train %s" % trid, "Error", wx.OK|wx.ICON_ERROR)
			dlg.ShowModal()
			dlg.Destroy()
			return

		try:
			if direction == FORWARD:
				rearBlock = bl[REVERSE]
			else:
				rearBlock = bl[FORWARD]

		except IndexError:
			dlg = wx.MessageDialog(self, "Unable to determine block for train %s" % trid, "Error", wx.OK|wx.ICON_ERROR)
			dlg.ShowModal()
			dlg.Destroy()
			return

		if direction == REVERSE:
			east = not east

		adj = self.rrserver.Get("blockadjacency", {})
		if adj is None:
			dlg = wx.MessageDialog(self, "No Adjacency Data Returned", "NDR", style=wx.OK|wx.ICON_INFORMATION)
			dlg.ShowModal()
			dlg.Destroy()
			self.Destroy()
			return

		try:
			abl = adj[blk]
		except KeyError:
			dlg = wx.MessageDialog(self, "No movement possibilities for train %s" % trid, "Error", wx.OK|wx.ICON_ERROR)
			dlg.ShowModal()
			dlg.Destroy()
			return

		print(json.dumps(adj[blk], indent=2))
		if east:
			wantedBlock = abl[-1]
		else:
			wantedBlock = abl[0]

		if wantedBlock == "None":
			wantedBlock = None
		else:
			wantedBlock = BlockNameMap.get(wantedBlock, wantedBlock)

		if rearBlock == "None":
			rearBlock = None
		else:
			rearBlock = BlockNameMap.get(rearBlock, rearBlock)

		if wantedBlock is None:
			wantedBlocks = None
		elif wantedBlock in SubBlocks:
			wantedBlocks = SubBlocks[wantedBlock]
		else:
			wantedBlocks = [wantedBlock]

		if rearBlock is None:
			rearBlocks = None
		elif rearBlock in SubBlocks:
			rearBlocks = SubBlocks[rearBlock]
		else:
			rearBlocks = [rearBlock]

		if not rearOnly:
			if wantedBlocks is None:
				dlg = wx.MessageDialog(self, "no possible movement in wanted direction", "Error",
						wx.OK | wx.ICON_ERROR)
				dlg.ShowModal()
				dlg.Destroy()
				return

			for b in wantedBlocks:
				self.parent.OccupyBlock(b, True)

		if bringUpRear or rearOnly:
			if rearBlocks is None:
				dlg = wx.MessageDialog(self, "no possible rear movement in wanted direction", "Error",
						wx.OK | wx.ICON_ERROR)
				dlg.ShowModal()
				dlg.Destroy()
				return

			for b in rearBlocks:
				self.parent.OccupyBlock(b, False)

	def OnClose(self, evt):
		self.closer()


class TrainListCtrl(wx.ListCtrl):
	def __init__(self, parent, height=320):
		wx.ListCtrl.__init__(self, parent, wx.ID_ANY, size=wx.Size(736, height),
			style=wx.LC_REPORT + wx.LC_VIRTUAL + wx.LC_SINGLE_SEL)
		self.parent = parent
		self.roster = None
		self.trains = {}
		self.order = []
		self.SetFont(
			wx.Font(wx.Font(16, wx.FONTFAMILY_ROMAN, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD, faceName="Arial")))

		self.normalA = wx.ItemAttr()
		self.normalB = wx.ItemAttr()
		self.normalA.SetBackgroundColour(wx.Colour(225, 255, 240))
		self.normalB.SetBackgroundColour(wx.Colour(138, 255, 197))

		self.InsertColumn(0, "Train")
		self.SetColumnWidth(0, 100)
		self.InsertColumn(1, "iName")
		self.SetColumnWidth(1, 100)
		self.InsertColumn(2, "E/W")
		self.SetColumnWidth(2, 56)
		self.InsertColumn(3, "Loco")
		self.SetColumnWidth(3, 80)
		self.InsertColumn(4, "Blocks")
		self.SetColumnWidth(4, 400)
		self.SetItemCount(0)

	def SetData(self, trainList):
		self.trains = trainList
		self.order = sorted(trainList.keys(), key=self.BuildTrainKey)
		self.RefreshAll()
	#
	# def ChangeSize(self, sz):
	# 	self.SetSize(sz[0] - 56, sz[1] - 84)
	# 	self.SetColumnWidth(7, sz[0] - 876 - 56)

	def RefreshAll(self):
		self.SetItemCount(len(self.order))
		if len(self.order) > 0:
			self.RefreshItems(0, len(self.order) - 1)

	def BuildTrainKey(self, trid):
		if trid.startswith("??"):
			return "ZZ%s" % trid
		else:
			return "AA%s" % trid

	def GetActiveTrain(self, index):
		try:
			trid = self.order[index]
		except IndexError:
			return None

		return trid

	def OnGetItemText(self, item, column):
		trid = self.order[item]
		tr = self.trains[trid]

		if column == 0:
			return trid

		elif column == 1:
			return tr.get("iname", "")

		elif column == 2:
			east = tr.get("east", None)
			return "?" if east is None else "E" if east else "W"

		elif column == 3:
			loco = tr.get("loco", None)
			return "??" if loco is None else loco

		elif column == 4:
			bl = reversed(tr["blocks"])
			return ", ".join(bl)

		return ""

	def OnGetItemAttr(self, item):
		if item % 2 == 1:
			return self.normalB
		else:
			return self.normalA