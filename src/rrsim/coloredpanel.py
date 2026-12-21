import wx


class ColoredPanel(wx.Panel):
	def __init__(self, parent, color):
		super(ColoredPanel, self).__init__(parent)
		self.color = color
		self.Bind(wx.EVT_PAINT, self.OnPaint)

	def OnPaint(self, event):
		dc = wx.PaintDC(self)

		dc.SetBrush(wx.Brush(self.color))
		dc.SetPen(wx.TRANSPARENT_PEN)

		w, h = self.GetClientSize()
		dc.DrawRectangle(0, 0, w, h)