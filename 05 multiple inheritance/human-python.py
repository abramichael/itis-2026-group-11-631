# no need to do interfaces and talks about upcasting in python

class Human:
	def callSomebody(self, p):
	    p.call()
	
	def makePhoto(self, c):
		c.makePhoto()
		
# =========================

s = SmartPhone()
human = Human()

human.callSomebody(s)
human.makePhoto(s)