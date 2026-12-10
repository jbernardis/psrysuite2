import os
import wx
import logging
import sys

cmdFolder = os.getcwd()
if cmdFolder not in sys.path:
	sys.path.insert(0, cmdFolder)

from mainframe import RRSimFrame

loglevel = logging.DEBUG
fn = "rrsim"
logging.basicConfig(filename=os.path.join(os.getcwd(), "logs", "%s.log" % fn), filemode='w', format='%(asctime)s %(message)s', level=loglevel)

# ofp = open(os.path.join(os.getcwd(), "output", "rrsim.out"), "w")
# efp = open(os.path.join(os.getcwd(), "output", "rrsim.err"), "w")
#
# sys.stdout = ofp
# sys.stderr = efp


class App(wx.App):
	def OnInit(self):
		self.frame = RRSimFrame()
		self.frame.Show()
		return True


app = App(False)
app.MainLoop()
