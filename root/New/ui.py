import math ## <- add up top

## Add this or replace the old AnimatedTextBox

class AnimatedTextBox(Window):
	def __init__(self):
		Window.__init__(self)
		self._Initialize()
		self.CreateElements()
	def __del__(self):
		Window.__del__(self)
		self._Initialize()
	def _Initialize(self):
		self.textInfoImage = None
		self.textInfo = None
		self.isAnimating = False
		self.animationStartTime = 0
		self.originalXPos = 0
		self.textWidth = 0
		self.containerWidth = 0
		self.isReturning = False
		self.currentXPos = 0
		self.startXPos = 0
		self.userOverIn = None
		self.userOverOut = None
		self.userClick = None
		self.pixelsPerSecond = 100
		self.fullText = ""
		self.ellipsisText = ""
		self.isShowingFullText = False
		self._textAlign = None
	def CreateElements(self):
		self.textInfoImage = Button()
		self.textInfoImage.SetParent(self)
		self.textInfoImage.SetPosition(0, 0)
		self.textInfoImage.SetSize(0, 0)
		self.textInfoImage.SetOverEvent(__mem_func__(self.__OverInTextBox))
		self.textInfoImage.SetOverOutEvent(__mem_func__(self.__OverOutTextBox))
		self.textInfoImage.Show()
		self.textInfo = TextLine()
		self.textInfo.SetParent(self.textInfoImage)
		self.textInfo.SetPosition(0, 0)
		if localeInfo.IsARABIC():
			self.textInfo.SetWindowHorizontalAlignRight()
		else:
			self.textInfo.SetWindowHorizontalAlignLeft()
		if app.ENABLE_CLIP_MASK:
			self.textInfo.SetClippingMaskWindow(self.textInfoImage)
		self.textInfo.Show()
	def __BuildEllipsisText(self):
		if self.containerWidth <= 0:
			return
		self.ellipsisText = self.fullText
		if self.textWidth <= self.containerWidth:
			self.__SetText(self.fullText)
			self.isShowingFullText = True
			return
		text = self.fullText
		ellipsis = "..."
		while len(text) > 0:
			testText = self.__Ellipsize(text, ellipsis)
			self.__SetText(testText)
			width = self.textInfo.GetTextSize()[0]
			if width <= self.containerWidth:
				self.ellipsisText = testText
				self.isShowingFullText = False
				return
			text = text[:-1]
		self.ellipsisText = ellipsis
		self.__SetText(self.ellipsisText)
		self.isShowingFullText = False
	def SetTextSpeed(self, speed = 100):
		self.pixelsPerSecond = speed
	def __SetText(self, t):
		self.textInfo.SetText(t)
		if self._textAlign == "left":
			self.textInfo.SetHorizontalAlignRight()
		elif self._textAlign == "right":
			self.textInfo.SetHorizontalAlignLeft()
		elif self._textAlign == "center":
			self.textInfo.SetHorizontalAlignCenter()
	def __Ellipsize(self, text, ellipsis):
		# dots go on the side OPPOSITE the text origin; in Arabic (RTL) the
		# neutral dots get reordered, so we prepend to land them on the right
		arabic = localeInfo.IsARABIC()
		if self._textAlign == "left":
			return (ellipsis + text) if arabic else (text + ellipsis)
		elif self._textAlign == "right":
			return (text + ellipsis) if arabic else (ellipsis + text)
		return text + ellipsis
	def SetTextAlign(self, align):
		self._textAlign = align
		if align == "center":
			self.textInfo.SetWindowHorizontalAlignCenter()
			self.textInfo.SetHorizontalAlignCenter()
		elif align == "right":
			# anchor block right, text grows left
			self.textInfo.SetWindowHorizontalAlignRight()
			self.textInfo.SetHorizontalAlignLeft()
		else:
			# anchor block left, text grows right
			if localeInfo.IsARABIC():
				self.textInfo.SetWindowHorizontalAlignLeft()
			self.textInfo.SetHorizontalAlignRight()
		if self.fullText:
			self.__BuildEllipsisText()
	def SetUserOverInEvent(self, func):
		self.userOverIn = func
	def SetUserOverOutEvent(self, func):
		self.userOverOut = func
	def SetUserClickEvent(self, func):
		if isinstance(func, tuple):
			self.textInfoImage.SetEvent(func[0], *func[1:])
		else:
			self.textInfoImage.SetEvent(func)
	def __OverInTextBox(self):
		self.textInfo.SetFontColor(0.94, 0.85, 0.68)
		if self.textWidth > self.containerWidth:
			self.__SetText(self.fullText)
			self.isShowingFullText = True
			self.isAnimating = True
			self.isReturning = False
			self.animationStartTime = app.GetTime()
			self.startXPos = self.currentXPos
		if self.userOverIn:
			if isinstance(self.userOverIn, tuple):
				self.userOverIn[0](*self.userOverIn[1:])
			else:
				self.userOverIn()
	def __OverOutTextBox(self):
		self.textInfo.SetFontColor(0.9020, 0.8157, 0.6353)
		if self.textWidth > self.containerWidth:
			self.isReturning = True
			self.isAnimating = False
			self.animationStartTime = app.GetTime()
			self.startXPos = self.currentXPos
		if self.userOverOut:
			if isinstance(self.userOverOut, tuple):
				self.userOverOut[0](*self.userOverOut[1:])
			else:
				self.userOverOut()
	def SetSizeInfo(self, w, h):
		self.textInfoImage.SetSize(w, h)
		self.SetSize(w, h)
		self.containerWidth = w
		if self.fullText:
			self.__BuildEllipsisText()
	def SetImageSize(self, w, h):
		self.SetSizeInfo(w, h)
	def SetTextInfo(self, text, x=0, y=0):
		if self.textInfo:
			self.fullText = text
			self.__SetText(text)
			self.textInfo.SetPosition(x, y)
			self.textInfo.SetFontColor(0.9020, 0.8157, 0.6353)
			self.originalXPos = x
			self.currentXPos = x
			self.textWidth = self.textInfo.GetTextSize()[0]
			self.__BuildEllipsisText()
	def OnRender(self):
		if self.textWidth <= self.containerWidth:
			return
		currentTime = app.GetTime()
		timePassed = currentTime - self.animationStartTime
		moveDistance = self.textWidth - self.containerWidth
		if self.isAnimating and not self.isReturning:
			if not self.isShowingFullText:
				self.__SetText(self.fullText)
				self.isShowingFullText = True
			distanceMoved = timePassed * self.pixelsPerSecond
			progress = min(distanceMoved / moveDistance, 1.0) if moveDistance > 0 else 1.0
			totalMove = (self.originalXPos - moveDistance) - self.startXPos
			newX = self.startXPos + (totalMove * progress)
			if progress >= 1.0:
				self.isAnimating = False
		elif self.isReturning:
			distanceMoved = timePassed * self.pixelsPerSecond
			distance = abs(self.startXPos - self.originalXPos)
			progress = min(distanceMoved / distance, 1.0) if distance > 0 else 1.0
			totalMove = self.originalXPos - self.startXPos
			newX = self.startXPos + (totalMove * progress)
			if progress >= 1.0:
				self.isReturning = False
				newX = self.originalXPos
				if self.ellipsisText:
					self.__SetText(self.ellipsisText)
					self.isShowingFullText = False
		else:
			newX = self.currentXPos
		self.currentXPos = int(newX)
		self.textInfo.SetPosition(self.currentXPos, self.textInfo.GetLocalPosition()[1])
		
class ToggleSwitch(Window):
	MAIN_PATH = "d:/ymir work/ui/game/toggle_switch/special/"
	def __init__(self):
		Window.__init__(self)
		self._Initialize()
		self.CreateElements()
		
	def __del__(self):
		Window.__del__(self)
	
	def _Initialize(self):
		self.backgroundImage = None
		self.checkImage = None
		self.textInfo = None
		if app.ENABLE_CLIP_MASK:
			self.subtextInfoImage = None
		else:
			self.subtextInfo = None
		
		self.eventFunc = { "ON_CHECK" : None, "ON_UNCKECK" : None, }
		self.eventArgs = { "ON_CHECK" : None, "ON_UNCKECK" : None, }
		
		self.isChecked = False
		self.animationProgress = 0
		self.animationDuration = 10
		self.isAnimating = False
		
		self.uncheckedXPosition = 0
		self.checkedXPosition = 16
		self.animationDistance = self.checkedXPosition - self.uncheckedXPosition
	
	def CreateElements(self):
		self.backgroundImage = ImageBox()
		self.backgroundImage.SetParent(self)
		self.backgroundImage.AddFlag("not_pick")
		if app.ENABLE_CLIP_MASK:
			self.backgroundImage.SetPosition(130, 0)
		else:
			self.backgroundImage.SetPosition(0, 0)
		self.backgroundImage.LoadImage(self.MAIN_PATH + "bg.png")
		self.backgroundImage.Show()
		
		self.checkImage = ImageBox()
		self.checkImage.SetParent(self.backgroundImage)
		self.checkImage.AddFlag("not_pick")
		self.checkImage.SetPosition(self.uncheckedXPosition, 0)
		self.checkImage.LoadImage(self.MAIN_PATH + "Unchecked.png")
		self.checkImage.Show()
		
		self.textInfo = TextLine()
		self.textInfo.SetParent(self)
		self.textInfo.SetPosition(0, 0)
		self.textInfo.SetWindowHorizontalAlignRight()
		self.textInfo.Show()
		
		if app.ENABLE_CLIP_MASK:
			self.subtextInfoImage = AnimatedTextBox()
			self.subtextInfoImage.SetParent(self)
			self.subtextInfoImage.SetPosition(0, 0)
			self.subtextInfoImage.SetSizeInfo(215, 60)
			self.subtextInfoImage.SetWindowHorizontalAlignRight()
			self.subtextInfoImage.Show()
		else:
			self.subtextInfo = TextLine()
			self.subtextInfo.SetParent(self)
			self.subtextInfo.SetPosition(0, 0)
			self.subtextInfo.SetWindowHorizontalAlignRight()
			self.subtextInfo.Show()
		
		if app.ENABLE_CLIP_MASK:
			self.SetSize(self.backgroundImage.GetWidth() + 215 + 50, self.backgroundImage.GetHeight() + 13)
		else:
			self.SetSize(self.backgroundImage.GetWidth(), self.backgroundImage.GetHeight())
		
		self.backgroundImage.SetWindowHorizontalAlignCenter()
		
	def SetTextInfo(self, info, x = 50, y = -2):
		if self.textInfo:
			self.textInfo.SetText(info)
			self.textInfo.SetPosition(x, y)
	
	def SetTextPosition(self, x, y):
		self.textInfo.SetPosition(x, y)

	def SetSubTextInfo(self, info, x = 50, y = 13):
		if app.ENABLE_CLIP_MASK:
			if self.subtextInfoImage:
				self.subtextInfoImage.SetPosition(213 + 50, 13)
				self.subtextInfoImage.SetTextInfo(info)
				self.textInfo.SetFontName("Tahoma :14")
		else:
			if self.subtextInfo:
				self.subtextInfo.SetText(info)
				self.subtextInfo.SetPosition(x, y)
				self.subtextInfo.SetPackedFontColor(0xff9c9c9c)
				self.textInfo.SetFontName("Tahoma :14")
		
	def SetCheckStatus(self, flag):
		if flag != self.isChecked:
			self.isChecked = flag
			self.StartAnimation()
	
	def GetCheckStatus(self):
		if self.checkImage:
			return self.isChecked
			
		return False
		
	def SetEvent(self, func, *args):
		result = self.eventFunc.has_key(args[0])		
		if result :
			self.eventFunc[args[0]] = func
			self.eventArgs[args[0]] = args
		else :
			print "[ERROR] ui.py SetEvent, Can`t Find has_key : %s" % args[0]
		
	def OnMouseLeftButtonUp(self):
		if not self.isAnimating:
			self.isChecked = not self.isChecked
			self.StartAnimation()

			if self.isChecked and self.eventFunc["ON_CHECK"]:
				apply(self.eventFunc["ON_CHECK"], self.eventArgs["ON_CHECK"])
			elif not self.isChecked and self.eventFunc["ON_UNCKECK"]:
				apply(self.eventFunc["ON_UNCKECK"], self.eventArgs["ON_UNCKECK"])

	def StartAnimation(self):
		self.isAnimating = True
		self.animationProgress = 0
		self.checkImage.Show()

	def OnRender(self):
		if self.isAnimating:
			self.animationProgress += 1
			progress = float(self.animationProgress) / self.animationDuration

			if progress <= 1:
				x_offset = int(math.sin(progress * math.pi / 2) * self.animationDistance)
				
				if self.isChecked:
					self.checkImage.SetPosition(self.uncheckedXPosition + x_offset, 0)
					self.checkImage.LoadImage(self.MAIN_PATH + "Checked.png")
				else:
					self.checkImage.SetPosition(self.checkedXPosition - x_offset, 0)
					self.checkImage.LoadImage(self.MAIN_PATH + "Unchecked.png")
			else:
				self.isAnimating = False
				self.animationProgress = 0
				
				if self.isChecked:
					self.checkImage.SetPosition(self.checkedXPosition, 0)
					self.checkImage.LoadImage(self.MAIN_PATH + "Checked.png")
				else:
					self.checkImage.SetPosition(self.uncheckedXPosition, 0)
					self.checkImage.LoadImage(self.MAIN_PATH + "Unchecked.png")