import wx
import os
import logging


class Bkg(wx.Dialog):
	def __init__(self, parent):
		wx.Dialog.__init__(self, parent, wx.ID_ANY, "PSR", size=wx.Size(1400, 800))
		self.parent = parent
		self.Bind(wx.EVT_CLOSE, self.onClose)

		fp = os.path.join(os.getcwd(), "rrsim", "images", "diagram.bmp")
		bmp = wx.Image(fp, wx.BITMAP_TYPE_BMP).ConvertToBitmap()
		self.bmp = wx.StaticBitmap(self, wx.ID_ANY, bitmap=bmp)

		print("%d x %d" % (bmp.GetWidth(), bmp.GetHeight()))

	def onClose(self, _):
		self.Hide()

