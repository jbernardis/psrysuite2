import wx
import os


class Images:
	def __init__(self, idir):
		self.idir = idir

	def loadBmp(self, category, name):
		fp = os.path.join(self.idir, category, name+".bmp")
		bmp = wx.Image(fp, wx.BITMAP_TYPE_BMP).ConvertToBitmap()
		return bmp

