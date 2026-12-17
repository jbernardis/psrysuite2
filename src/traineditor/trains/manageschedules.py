import wx
import wx.adv

import re
import os
import subprocess
import qrcode
import openpyxl
from openpyxl.styles import Font, Border, Alignment, Side, PatternFill

import utilities.HTML as HTML
from traineditor.reports import Report
from traineditor.trains.choosetrains import ChooseTrainsDlg

BTNSZ = (120, 46)


def ExtractTemplate(tid):
	pattern = r'([A-Za-z0-9]+)\(([A-Za-z0-9]+)'
	m = re.search(pattern, tid)
	if not m:
		return tid, tid

	g = m.groups()
	if len(g) != 2:
		return tid, tid

	return g[0], g[1]


class ManageSchedules:
	def __init__(self, parent, roster, locos, trainList, rrserver, settings):
		self.roster = roster
		self.locos = locos
		self.trains = trainList
		self.parent = parent
		self.rrserver = rrserver
		self.settings = settings
		self.browser = self.settings.browser
		self.spreadsheet = self.settings.spreadsheet

		dlg = ChooseTrainsDlg(self.parent, trainList, rrserver, self.TrainCardsReport, self.ScheduleReport)
		rc = dlg.ShowModal()

		if rc == wx.ID_OK:
			sch = dlg.getResults()

		dlg.Destroy()

		if rc != wx.ID_OK:
			return

	def TrainCardsReport(self, sched):
		r = TrainCardsReport(self.parent, self.browser)
		r.TrainCards(self.roster, sched)

	def ScheduleReport(self, sched, selTrain, trainInfo):
		dlg = SchedParmsDlg(self.parent)
		rc = dlg.ShowModal()
		if rc != wx.ID_OK:
			dlg.Destroy()
			return

		odate, resume, html, excel = dlg.GetResults()
		dlg.Destroy()

		if not resume:
			selTrain = None

		r = SchedulesReport(self.parent, self.browser, self.spreadsheet, trainInfo,  odate, selTrain)

		if html:
			r.ScheduleReportHTML(self.roster, self.locos, sched, self.rrserver)

		if excel:
			r.ScheduleReportXL(self.roster, self.locos, sched, self.rrserver)


class SchedulesReport(Report):
	def __init__(self, parent, browser, spreadsheet, trinfo, odate, selTrain):
		Report.__init__(self, parent, browser, spreadsheet)
		self.parent = parent
		self.roster = None
		self.locos = None
		self.trInfo = trinfo
		self.selectedTrain = selTrain
		self.odate = odate
		self.passengerFill = PatternFill(start_color="FF8AFFBB", fill_type="solid")
		self.freightFill = PatternFill(start_color="FFFFB6B2", fill_type="solid")

	@staticmethod
	def GetRange(sched, selectedTrain):
		if selectedTrain is None:
			return list(range(len(sched)))

		try:
			ix = sched.index(selectedTrain)
		except ValueError:
			return list(range(len(sched)))

		return list(range(ix, len(sched))) + list(range(ix))

	def ScheduleReportHTML(self, roster, locos, sched, rrserver):
		self.roster = roster
		self.locos = locos

		if sched is None:
			dlg = wx.MessageDialog(self.parent, "No Schedule Information provided",
				"No Schedule Specified",
				wx.OK | wx.ICON_INFORMATION)

			dlg.ShowModal()
			dlg.Destroy()
			return

		css = HTML.StyleSheet()
		css.addElement("table", {"border-collapse": "collapse", "border-spacing": "0", "width": "230mm",
								 "font-family": 'Arial, sans-serif', "font-size": "14px", "margin-left": "auto",
								 "margin-right": "auto"})
		css.addElement("th", {'text-align': 'center', 'overflow': 'hidden'})
		css.addElement("td", {'text-align': 'center', 'overflow': 'hidden'})
		css.addElement("table, th, td", {'border': "1px solid black", 'border-collapse': 'collapse'})
		css.addElement("td.index", {"width": "10mm", "font-weight": "bold"})
		css.addElement("td.trainid", {"width": "20mm", "font-weight": "bold"})
		css.addElement("td.dir", {"width": "10mm", "font-weight": "bold"})
		css.addElement("td.loco", {"width": "20mm", "font-weight": "bold"})
		css.addElement("td.locodesc", {"width": "340mm", "font-weight": "bold", "font-size": "12px"})
		css.addElement("td.engineer", {"width": "60mm"})
		css.addElement("td.origin", {"width": "32mm", "font-weight": "bold"})
		css.addElement("td.terminus", {"width": "32mm", "font-weight": "bold"})
		css.addElement("td.freight", {"background-color": "#FFB6B2"})
		css.addElement("td.passenger", {"background-color": "#8AFFBB"})
		css.addElement("td.east", {"background-color": "#FFB6B2"})
		css.addElement("td.west", {"background-color": "#8AFFBB"})
		css.addElement("p.header", {"font-family": 'Arial, sans-serif', "font-size": "30px", "font-weight": "bold"})

		html = HTML.starthtml()
		html += HTML.head(HTML.style({'type': "text/css", 'media': "screen, print"}, css))

		html += HTML.startbody()

		header = HTML.tr({},
					HTML.th({}, ""),
					HTML.th({}, "Train"),
					HTML.th({}, "Dir"),
					HTML.th({}, "Loco"),
					HTML.th({}, "Description"),
					HTML.th({}, "Eng"),
					HTML.th({}, "Origin"),
					HTML.th({}, "Terminus"),
					)

		rows = []
		rowx = 1
		sch = sched.getSchedule()
		schSeq = self.GetRange(sch, self.selectedTrain)
		for tx in schSeq:
			tid = sch[tx]
			tinfo = None if self.trInfo is None else self.trInfo.get(tid, None)
			rows.append(self.formatTableRow(tid, tinfo, rowx))
			rowx += 1

		if len(rows) > 0:
			html += HTML.div({"style": "height: 10px"})
			html += HTML.p({'align': 'center', 'class': 'header'}, "Train Schedule for %s" % self.odate)
			html += HTML.table({}, header, "".join(rows))

		rows = []
		rowx = 1
		for tid in sched.getExtras():
			tinfo = None if self.trInfo is None else self.trInfo.get(tid, None)
			rows.append(self.formatTableRow(tid, tinfo, rowx, alpha=True))
			rowx += 1

		if len(rows) > 0:
			html += HTML.div({"style": "height: 50px"})
			html += HTML.p({'align': 'center', 'class': 'header'}, "Extra Trains")
			html += HTML.table({}, header, "".join(rows))

		html += HTML.endbody()
		html += HTML.endhtml()

		self.openBrowser("Schedule", html)

	def formatTableRow(self, tid, tinfo, rowx, alpha=False):
		if "(" in tid:
			trid, template = ExtractTemplate(tid)
		else:
			template = tid
			trid = tid

		r = self.roster.get(template, None)
		if r is None:
			east = True
			if tinfo is not None and "track" in tinfo and tinfo["track"] is not None:
				origin = tinfo["track"]
			else:
				origin = ""
			terminus = ""
			if tinfo is not None and "loco" in tinfo and tinfo["loco"] is not None:
				loco = tinfo["loco"]
			else:
				loco = None
			desc = ""
		else:
			east = r["eastbound"]
			origin = "%s" % r["origin"]["loc"]
			trk = r["origin"]["track"]
			if tinfo is not None and "track" in tinfo and tinfo["track"] is not None:
				trk = tinfo["track"]

			if trk is not None:
				origin += "(%s)" % trk
			terminus = "%s" % r["terminus"]["loc"]
			trk = r["terminus"]["track"]
			if trk is not None:
				terminus += "(%s)" % trk
			loco = r.get("normalloco", None)
			desc = r.get("desc", "")

		if tinfo is not None:
			aloco = tinfo.get("loco", None)
			if aloco is not None and aloco != "??":
				loco = aloco

		if loco is None:
			loco = ""

		else:
			linfo = self.locos.getLoco(loco)
			if linfo is not None:
				if len(desc) == 0:
					desc = "" if linfo["desc"] is None else linfo["desc"]
				else:
					ld = "" if linfo["desc"] is None else linfo["desc"]
					if len(ld) > 0:
						desc = ld + " / " + desc

				if linfo["short"]:
					loco += "(s)"

		passenger = tid[0].isdigit()

		engineer = ""

		# colorClass = "passenger" if passenger else "freight"
		eastWestClass = "east" if east else "west"

		if alpha:
			index = chr(ord('A') + rowx - 1)
		else:
			index = "%-2d" % rowx

		return HTML.tr({},
				"\n   " + HTML.td({"class": "index"}, index) + "\n",
				"  " + HTML.td({"class": "trainid %s" % eastWestClass}, tid) + "\n",
				"  " + HTML.td({"class": "dir %s" % eastWestClass}, "E" if east else "W") + "\n",
				"  " + HTML.td({"class": "loco %s" % eastWestClass}, loco) + "\n",
				"  " + HTML.td({"class": "locodesc %s" % eastWestClass}, desc) + "\n",
				"  " + HTML.td({"class": "engineer"}, engineer) + "\n",
				"  " + HTML.td({"class": "origin %s" % eastWestClass}, origin) + "\n",
				"  " + HTML.td({"class": "terminus %s" % eastWestClass}, terminus) + "\n"
				) + "\n"

	def ScheduleReportXL(self, roster, locos, sched, rrserver):
		self.roster = roster
		self.locos = locos

		if sched is None:
			dlg = wx.MessageDialog(self.parent, "No Schedule Information provided",
				"No Schedule Specified",
				wx.OK | wx.ICON_INFORMATION)

			dlg.ShowModal()
			dlg.Destroy()
			return

		wb = openpyxl.Workbook()
		ws = wb.active

		ws.column_dimensions['A'].width = 6
		ws.column_dimensions['B'].width = 10
		ws.column_dimensions['C'].width = 10
		ws.column_dimensions['D'].width = 30
		ws.column_dimensions['E'].width = 6
		ws.column_dimensions['F'].width = 10
		ws.column_dimensions['G'].width = 14
		ws.column_dimensions['H'].width = 14

		ft14bold = Font(name='Arial', bold=True, size=14)
		ft12 = Font(name='Arial', size=12)
		ft14 = Font(name='Arial', size=14)
		aligncenter = Alignment(horizontal="center")

		ws.merge_cells('A2:G2')
		top_left_cell = ws['A2']
		top_left_cell.value = "Train Schedule for %s" % self.odate
		top_left_cell.alignment = Alignment(horizontal="center")
		top_left_cell.font = Font(name='Arial', bold=True, size=24)

		ws.title = "Schedule"
		ws.cell(row=4, column=1, value="")
		ws.cell(row=4, column=2, value="Train")
		ws.cell(row=4, column=3, value="Loco")
		ws.cell(row=4, column=4, value="Desc")
		ws.cell(row=4, column=5, value="Dir")
		ws.cell(row=4, column=6, value="Eng")
		ws.cell(row=4, column=7, value="Origin")
		ws.cell(row=4, column=8, value="Terminus")

		rowx = 5
		index = 1
		sch = sched.getSchedule()
		schSeq = self.GetRange(sch, self.selectedTrain)
		for tx in schSeq:
			tid = sch[tx]
			tinfo = None if self.trInfo is None else self.trInfo.get(tid, None)
			self.formatSheetRow(tid, tinfo, ws, rowx, index)
			rowx += 1
			index += 1

		border = Border(
			left=Side(border_style="thin", color='00000000'),
			right=Side(border_style="thin", color='00000000'),
			top=Side(border_style="thin", color='FF000000'),
			bottom=Side(border_style="thin", color='FF000000'))

		for row in ws["A4:H4"]:
			for cell in row:
				cell.font = ft14bold
				cell.alignment = aligncenter
				cell.border = border

		for row in ws["A5:H%s" % (rowx-1)]:
			for cell in row:
				cell.font = ft14
				cell.alignment = aligncenter
				cell.border = border

		for row in ws["D5:D%s" % (rowx-1)]:
			for cell in row:
				cell.font = ft12
				cell.border = border
				cell.alignment = Alignment(wrap_text=True, vertical='top', horizontal="center")

		if sched.lenExtras() > 0:
			rowx += 2

			ws.merge_cells("A%d:G%d" % (rowx, rowx))
			top_left_cell = ws['A%d' % rowx]
			top_left_cell.value = "Extra Trains"
			top_left_cell.alignment = Alignment(horizontal="center")
			top_left_cell.font = Font(name='Arial', bold=True, size=24)

			rowx += 2
			index = 1
			startrow = rowx
			for tid in sched.getExtras():
				tinfo = None if self.trInfo is None else self.trInfo.get(tid, None)
				self.formatSheetRow(tid, tinfo, ws, rowx, index, alpha=True)
				rowx += 1
				index += 1

			for row in ws["A%d:G%s" % (startrow, (rowx-1))]:
				for cell in row:
					cell.font = ft14
					cell.alignment = aligncenter
					cell.border = border

		if self.spreadsheet is None or self.spreadsheet.strip() == "":
			wildcard = "Excel (*.xlsx)|*.xlsx|All files (*.*)|*.*"

			dlg = wx.FileDialog(self.parent, message="Save file as ...", defaultDir=os.getcwd(),
				defaultFile="", wildcard=wildcard, style=wx.FD_SAVE | wx.FD_OVERWRITE_PROMPT)
			rc = dlg.ShowModal()
			if rc != wx.ID_OK:
				dlg.Destroy()
				return

			xlsfn = dlg.GetPath()
			wb.save(xlsfn)
			dlg.Destroy()
			dlg = wx.MessageDialog(self.parent, "Excel data saved to file\n%s" % xlsfn,
					"File Saved", wx.OK | wx.ICON_INFORMATION)
			dlg.ShowModal()
			dlg.Destroy()

		else:
			xlsfn = os.path.join(os.getcwd(), "report.xlsx")
			wb.save(xlsfn)
			process = subprocess.Popen([self.spreadsheet, xlsfn])

	def formatSheetRow(self, tid, tinfo, ws, rowx, index, alpha=False):
		if "(" in tid:
			trid, template = ExtractTemplate(tid)
		else:
			template = tid
			trid = tid

		r = self.roster.get(template, None)

		if r is None:
			east = True
			if tinfo is not None and "track" in tinfo and tinfo["track"] is not None:
				origin = tinfo["track"]
			else:
				origin = ""
			terminus = ""
			if tinfo is not None and "loco" in tinfo and tinfo["loco"] is not None:
				loco = tinfo["loco"]
			else:
				loco = None
			desc = ""
		else:
			east = r["eastbound"]
			origin = "%s" % r["origin"]["loc"]
			trk = r["origin"]["track"]
			if tinfo is not None and "track" in tinfo and tinfo["track"] is not None:
				trk = tinfo["track"]

			if trk is not None:
				origin += "(%s)" % trk

			terminus = "%s" % r["terminus"]["loc"]
			trk = r["terminus"]["track"]
			if trk is not None:
				terminus += "(%s)" % trk

			loco = r.get("normalloco", None)
			desc = r.get("desc", "")

		if tinfo is not None:
			aloco = tinfo.get("loco", None)
			if aloco is not None:
				loco = aloco

		if loco is None:
			loco = ""
		else:
			linfo = self.locos.getLoco(loco)
			if linfo is not None:
				if len(desc) == 0:
					desc = linfo["desc"]
				else:
					if len(linfo["desc"]) > 0:
						desc = linfo["desc"] + " / " + desc

				if "short" in linfo and linfo["short"]:
					loco += "(s)"

		passenger = tid[0].isdigit()

		engineer = ""

		colorClass = self.passengerFill if passenger else self.freightFill

		if alpha:
			idx = chr(ord('A') + index - 1)
		else:
			idx = "%-2d" % index

		ws.cell(row=rowx, column=1, value=idx)
		ws.cell(row=rowx, column=2, value=tid)
		ws.cell(row=rowx, column=2).fill = colorClass
		ws.cell(row=rowx, column=3, value=loco)
		ws.cell(row=rowx, column=4, value=desc)
		ws.cell(row=rowx, column=5, value="E" if east else "W")
		ws.cell(row=rowx, column=6, value=engineer)
		ws.cell(row=rowx, column=7, value=origin)
		ws.cell(row=rowx, column=8, value=terminus)


class TrainCardsReport (Report):
	def __init__(self, parent, browser):
		Report.__init__(self, parent, browser, None)
		self.roster = None

	def TrainCards(self, roster, sched):
		self.roster = roster

		if sched is None:
			dlg = wx.MessageDialog(self.parent, "No Schedule Information provided",
				"No Schedule Specified",
				wx.OK | wx.ICON_INFORMATION)

			dlg.ShowModal()
			dlg.Destroy()
			return

		ct = 0
		for flag in sched.getSchedule():
			if flag:
				ct += 1

		ctx = 0
		for flag in sched.getExtras():
			if flag:
				ctx += 1

		if ct+ctx == 0:
			dlg = wx.MessageDialog(self.parent, "No Train Cards chosen - skipping report",
						"Nothing to print",
						wx.OK | wx.ICON_INFORMATION)
			dlg.ShowModal()
			dlg.Destroy()
			return

		css = HTML.StyleSheet()
		css.addElement("div.page", {"page-break-inside": "avoid"})
		css.addElement("*", {"box-sizing": "border-box"})
		css.addElement(".row", {"margin-left": "-5px", "margin-right": "-5px", "height": "107mm"})
		css.addElement(".column", {"float": "left", "width": "136mm", "padding": "1px"})
		css.addElement(".row::after", {"content": '""', "clear": "both", "display": "table"})
		css.addElement("tr.qrrow", {"height": "15mm"})
		css.addElement("table", {"border-collapse": "collapse", "border-spacing": "0", "width": "100%", "height": "106mm", "font-family": '"Times New Roman", Times, serif', "font-size": "16px"})
		css.addElement("td.trainid", {"width": "36.4%", "padding-left": "50px", "padding-top": "10px", "font-size": "28px", "font-weight": "bold"})
		css.addElement("td.qr", {"width": "36.4%", "padding-left": "150px"})
		css.addElement("td.firstcol", {"width": "36.4%", "padding-left": "50px"})
		css.addElement("td.secondcol", {"width": "10%"})
		css.addElement("tr.datarow", {"height": "5mm"})
		css.addElement("tr.descrow", {"height": "5mm"})
		css.addElement("td", {"text-align": "left", "padding-left": "6px"})
		css.addElement("td.cardnumber", {"text-align": "right", "padding-right": "50px"})

		html  = HTML.starthtml()
		html += HTML.head(HTML.style({'type': "text/css", 'media': "screen, print"}, css))

		html += HTML.startbody()

		cards = []

		tx = 0
		for tid in sched.getSchedule():
			if "(" in tid:
				trid, template = ExtractTemplate(tid)
			else:
				template = tid
				trid = tid
			self.TrainQRCode(trid)
			cards.append(self.formatTrainCard(trid, template, roster[template], "%d" % (tx+1)))
			tx += 1

		tx = 0
		for tid in sched.getExtras():
			if "(" in tid:
				trid, template = ExtractTemplate(tid)
			else:
				template = tid
				trid = tid

			self.TrainQRCode(trid)
			cn = chr(ord('A') + tx)
			cards.append(self.formatTrainCard(trid, template, roster[template], cn))
			tx += 1

		nCards = len(cards)

		divs = []
		for i in range(0, nCards-1, 2):
			divs.append(HTML.div({"class": "row"}, cards[i], cards[i+1]))

		if nCards%2 != 0:
			divs.append(HTML.div({"class": "row"}, cards[-1]))

		dx = 0
		while dx < len(divs):
			if dx == len(divs)-1:
				html += HTML.div({"class": "page"}, divs[dx])
			else:
				html += HTML.div({"class": "page"}, divs[dx], divs[dx+1])

			dx += 2

		html += HTML.endbody()
		html += HTML.endhtml()

		self.openBrowser("Train Cards", html)

	def TrainQRCode(self, tid):
		qr = qrcode.QRCode(
			version=1,
			error_correction=qrcode.constants.ERROR_CORRECT_L,
			box_size=3,
			border=4,
		)
		qr.add_data("TRAIN: %s" % tid)
		qr.make(fit=True)
		img = qr.make_image(fill_color="black", back_color="white")
		# img = qrcode.make('TRAIN: CFYD')
		type(img)  # qrcode.image.pil.PilImage
		fn = os.path.join(os.getcwd(), "data", "qrcodes", "train_%s.png" % tid)
		img.save(fn)

	def formatTrainCard(self, tid, template, tinfo, tx):
		fn = os.path.join("data", "qrcodes", "train_%s.png" % tid)
		img = HTML.img({"src": fn})
		trid = tid
		if template != tid:
			trid = "%s(%s)" % (tid, template)
		trainIdRow = HTML.tr({}, HTML.td({"class": "trainid", "colspan": "2"}, trid), HTML.td({"class": "qr"}, img))
		emptyRow = HTML.tr({"class": "datarow"}, HTML.td({}, HTML.nbsp()))
		descr = "%sbound %s" % ("East" if tinfo["eastbound"] else "West", tinfo["desc"])
		if tinfo["cutoff"]:
			descr += " (via cutoff)"
		descRow = HTML.tr({"class": "descrow"}, HTML.td({"class": "firstcol", "colspan": "3"}, descr))
		cardNumberRow = HTML.tr({}, HTML.td({}, ""), HTML.td({}, ""), HTML.td({"class": "cardnumber"}, tx))

		stepRows = []
		for stp in tinfo["tracker"]:
			row = HTML.tr({"class": "datarow"},
						HTML.td({"class": "firstcol"}, stp[0]),
						HTML.td({"class": "secondcol"}, "" if stp[2] == 0 else ("(%2d)" % stp[2])),
						HTML.td({}, stp[1])
			)
			stepRows.append(row)

		nRows = len(stepRows)
		nEmpty = 10 - nRows

		table = HTML.table({},
			trainIdRow,
			descRow,
			emptyRow,
			" ".join(stepRows),
			nEmpty * emptyRow,
			cardNumberRow
		)

		return HTML.div({"class": "column"}, table)


class SchedParmsDlg(wx.Dialog):
	def __init__(self, parent):
		wx.Dialog.__init__(self, parent, style=wx.DEFAULT_FRAME_STYLE)
		self.Bind(wx.EVT_CLOSE, self.OnClose)

		self.fmtHTML = True
		self.fmtExcel = False

		self.stReportDate = wx.StaticText(self, wx.ID_ANY, "Date of Operations")
		self.dpToday = wx.adv.DatePickerCtrl(self, size=(120, -1),
						style=wx.adv.DP_DROPDOWN | wx.adv.DP_SHOWCENTURY)

		self.cbResumeAtSelected = wx.CheckBox(self, wx.ID_ANY, "Resume at selected train")
		self.cbResumeAtSelected.SetValue(False)
		self.rbFormat = wx.RadioBox(self, wx.ID_ANY, "Output Format", choices=["HTML", "Excel"], majorDimension=1, style=wx.RA_SPECIFY_COLS)
		self.Bind(wx.EVT_RADIOBOX, self.OnRbFormat, self.rbFormat)

		self.bOK = wx.Button(self, wx.ID_ANY, "OK")
		self.Bind(wx.EVT_BUTTON, self.OnBOK, self.bOK)

		self.bCancel = wx.Button(self, wx.ID_ANY, "Cancel")
		self.Bind(wx.EVT_BUTTON, self.OnBCancel, self.bCancel)

		vsz = wx.BoxSizer(wx.VERTICAL)
		vsz.AddSpacer(20)

		vsz.Add(self.stReportDate, 0, wx.ALIGN_CENTER_HORIZONTAL)
		vsz.Add(self.dpToday, 0, wx.ALIGN_CENTER_HORIZONTAL)
		vsz.AddSpacer(10)

		vsz.Add(self.cbResumeAtSelected, 0, wx.LEFT, 40)
		vsz.AddSpacer(20)

		vsz.Add(self.rbFormat, 0, wx.LEFT, 40)
		vsz.AddSpacer(5)

		bsz = wx.BoxSizer(wx.HORIZONTAL)
		bsz.AddSpacer(20)
		bsz.Add(self.bOK)
		bsz.AddSpacer(30)
		bsz.Add(self.bCancel)
		bsz.AddSpacer(20)

		vsz.Add(bsz)
		vsz.AddSpacer(20)

		hsz = wx.BoxSizer(wx.HORIZONTAL)
		hsz.AddSpacer(20)
		hsz.Add(vsz)
		hsz.AddSpacer(20)

		self.SetSizer(hsz)
		self.Fit()
		self.Layout()

	def OnRbFormat(self, evt):
		ix = self.rbFormat.GetSelection()
		if ix == wx.NOT_FOUND:
			fmt = "HTML"
		else:
			fmt = self.rbFormat.GetString(ix)

		if fmt == "Excel":
			self.fmtExcel = True
			self.fmtHTML = False
		else:
			self.fmtExcel = False
			self.fmtHTML = True

	def OnClose(self, _):
		self.EndModal(wx.ID_CANCEL)

	def OnBCancel(self, _):
		self.EndModal(wx.ID_CANCEL)

	def OnBOK(self, _):
		self.EndModal(wx.ID_OK)

	def GetResults(self):
		dt = self.dpToday.GetValue()
		dstr = dt.Format("%d-%b-%Y")
		return dstr, self.cbResumeAtSelected.IsChecked(), self.fmtHTML, self.fmtExcel




