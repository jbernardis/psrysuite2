import os
import sys

cmdFolder = os.getcwd()
if cmdFolder not in sys.path:
	sys.path.insert(0, cmdFolder)

lfn = os.path.join(os.getcwd(), "logs", "rrsim.log")

import logging
import threading
import serial
import time

MAXTRIES = 5


def setBit(obyte, obit, val):
	if val != 0:
		return (obyte | (1 << obit)) & 0xff
	else:
		return (obyte & ~(1 << obit)) & 0xff


def getBit(ibyte, ibit):
	if ibit < 0 or ibit > 7:
		# bit index is out of range
		return 0
	mask = 1 << (7-ibit)
	b = int(bytes([ibyte]).hex(), 16)
	return 1 if b & mask != 0 else 0


class Bus:
	def __init__(self, tty):
		self.initialized = False
		self.tty = tty
		self.port = None
		self.cancelled = False

		self.open()

	def open(self):
		logging.info("Attempting to connect to serial port %s" % self.tty)
		try:
			self.port = serial.Serial(port=self.tty,
				baudrate=19200,
				bytesize=serial.EIGHTBITS,
				parity=serial.PARITY_NONE,
				stopbits=serial.STOPBITS_ONE)  #  ,
				#  timeout=0.02)
			self.port.reset_input_buffer()

		except serial.SerialException:
			self.port = None
			logging.error("Unable to Connect to serial port %s: serial exception" % self.tty)
			return False

		self.initialized = True
		logging.info("successfully connected")
		return True

	def isOpen(self):
		return self.port is not None

	def close(self):
		logging.info("closing serial port %s" % self.tty)
		self.port.close()
		self.initialized = False
		self.port = None

	def cancelRead(self):
		self.cancelled = True
		if not self.initialized:
			return
		self.port.cancel_read()

	def recv(self, nbytes):
		if not self.initialized:
			return None

		if self.cancelled:
			return None

		tries = 0
		inbuf = []
		remaining = nbytes
		while tries < MAXTRIES and remaining > 0 and not self.cancelled:
			try:
				b = self.port.read(remaining)
			except Exception as e:
				logging.error("Exception %s when trying to read" % str(e))
				b = b""

			if len(b) == 0:
				tries += 1
			else:
				tries = 0
				inbuf.extend([bytes([b[i]]) for i in range(len(b))])
				remaining = nbytes - len(inbuf)

		if self.cancelled or len(inbuf) == 0:
			return None

		return list(reversed(inbuf))

	def recvAddress(self):
		if not self.initialized:
			return None

		if self.cancelled:
			return None

		tries = 0
		inbuf = []
		while tries < MAXTRIES and not self.cancelled:
			try:
				b = self.port.read(1)
			except Exception as e:
				logging.error("Exception %s when trying to read" % str(e))
				b = b""

			if len(b) == 0:
				tries += 1
			else:
				return int.from_bytes([b[0]], signed=False)

		return None

	def resetInputBuffer(self):
		if self.cancelled:
			return

		self.port.reset_input_buffer()

	def inWaiting(self):
		if self.cancelled:
			return 0

		return self.port.in_waiting

	def send(self, obytes):
		if self.cancelled:
			return False

		nbytes = len(obytes)
		outbuf = [int.from_bytes(x, signed=False) for x in list(reversed(obytes))]

		retries = 3;
		self.port.reset_input_buffer()
		self.port.reset_output_buffer()
		while retries > 0:
			try:
				retries -= 1
				self.port.reset_input_buffer()
				nb = self.port.write(outbuf)
			except Exception as e:
				logging.error("Exception %s when writing to bus" % str(e))
				nb = 0
			else:
				if nb == nbytes:
					break

			time.sleep(0.01)

		if retries <= 0:
			# failed to write - don't even try to read
			logging.error("Unsuccessful write to bus")
			return False

		return True


class NodeIO:
	def __init__(self, address, name, nbytes, bus):
		self.address = address
		self.name = name
		self.nbytes = nbytes
		self.bus = bus

		self.ibytes = [b"\x00" for _ in range(nbytes)]
		self.lastibytes = None
		self.obytes = [b"\x00" for _ in range(nbytes)]

	def SetBus(self, bus):
		self.bus = bus

	def Address(self):
		return self.address

	def InputBytes(self):
		return self.ibytes

	def SetInputBytes(self, ibytes):
		self.ibytes = ibytes

	def GetInputByte(self, bx):
		if bx < 0 or bx >= self.nbytes:
			return None

		return self.ibytes[bx]

	def SetInputByte(self, bx, val):
		if bx < 0 or bx >= self.nbytes:
			return False

		self.ibytes[bx] = val
		return True

	def OutputBytes(self):
		return self.obytes

	def SetOutputBytes(self, obytes):
		self.obytes = obytes

	def Exchange(self):
		onb = self.bus.recv(self.nbytes)
		if onb is None:
			logging.debug("no data received for address %x" % self.address)
			return None

		if len(onb) != self.nbytes:
			logging.debug("Address %x Unexpected number of bytes read: %s != %d" % (self.address, len(onb), self.nbytes))
			return None

		if self.bus.inWaiting() > 0:
			logging.debug("Still %d bytes in input buffer for address %x after reading %d: %s" % (self.bus.inWaiting(), self.address, self.nbytes, str(onb)))
			self.bus.resetInputBuffer()  #  throw the rest away

		self.bus.send(list(reversed(self.ibytes)))
		if len(self.ibytes) != self.nbytes:
			logging.debug("address %x output buffer length of %d bytes differs from expected of %d" % (self.address, len(self.ibytes), self.nbytes))

		changedBits = []
		for bx in range(len(onb)):
			if onb[bx] != self.obytes[bx]:
				cbits = self.GetChangedBits(self.obytes[bx], onb[bx])
				for bi, v in cbits:
					changedBits.append([bx, bi, v])
				self.obytes[bx] = onb[bx]

		if self.lastibytes is None or self.ibytes != self.lastibytes:
			ib = self.ibytes
			self.lastibytes = [i for i in self.ibytes]
		else:
			ib = []

		return [changedBits, self.obytes, ib]

	def GetChangedBits(self, old, new):
		result = []
		inew = int.from_bytes(new, signed=False)
		iold = int.from_bytes(old, signed=False)
		mask = inew ^ iold

		if mask != 0:
			for i in range(8):
				if mask & (1 << i) != 0:
					v = (1 << i) & inew
					if v != 0:
						v = 1
					result.append([i, v])

		return result


class RailroadBus(threading.Thread):
	def __init__(self, parent):
		threading.Thread.__init__(self)
		self.socketServer = None
		self.dispServer = None
		self.forever = False
		self.parent = parent
		self.rrBus = None
		self.connected = False
		
		logging.info("PSRY Suite - Railroad simulator starting")

		self.nodeInfo = [
			[0x11, "Yard", 6],
			[0x12, "Kale", 4],
			[0x13, "East jct", 2],
			[0x14, "Cornell Jct", 2],
			[0x15, "Yard SW", 5],
			[0x21, "Parson's Jct", 4],
			[0x22, "Port A", 9],
			[0x23, "Port B", 7],
			[0x31, "Latham", 5],
			[0x32, "Carlton", 5],
			[0x41, "Dell", 5],
			[0x42, "Foss", 3],
			[0x51, "Hyde Jct", 3],
			[0x52, "Hyde", 5],
			[0x61, "Shore", 7],
			[0x71, "Krulish", 3],
			[0x72, "Nassau W", 8],
			[0x73, "Nassau E", 4],
			[0x74, "Nassau NX", 3],
			[0x81, "Bank", 4],
			[0x91, "Cliveden", 4],
			[0x92, "Green Mountain", 3],
			[0x93, "Cliff", 8],
			[0x95, "Sheffield", 4]
		]
		self.nodeMap = {}

		for addr, nm, nb in self.nodeInfo:
			self.nodeMap[addr] = NodeIO(addr, nm, nb, self.rrBus)

	def SetPort(self, port):
		if port is None:
			# self.kill()
			self.rrBus.close()
			self.rrBus = None
			self.connected = False

		else:
			self.rrBus = Bus(port)
			logging.debug("Creating a new bus object with port as %s" % port)
			if not self.rrBus.isOpen():
				logging.debug("Open port failed")
				self.rrBus = None
				self.connected = False
				return False

			self.connected = True
			logging.debug("successfully opened bus object with port %s" % port)
			for nd in self.nodeMap.values():
				nd.SetBus(self.rrBus)

		return True

	def GetValues(self):
		v = {}
		for nd in self.nodeMap.values():
			v[nd.Address()] = {"input": nd.InputBytes(), "output": nd.OutputBytes()}

	def kill(self):
		logging.debug("attempting to kill bus thread")
		self.forever = False
		self.rrBus.close()
		self.connected = False

	def isKilled(self):
		return not self.forever

	def SetInputBits(self, addr, lbyx, lbix, lvalue):
		nd = self.nodeMap.get(addr, None)
		if nd is None:
			logging.error("Unknown node addressL %x, setting input bit" % addr)
			return False

		if not (len(lbyx) == len(lbix) == len(lvalue)):
			logging.error("byte list, bit list and value list must be of equal lengths")
			return False

		for byx, bix, value in zip(lbyx, lbix, lvalue):
			byteVal = nd.GetInputByte(byx)
			if byteVal is None:
				logging.error("byteval is None")
				return False

			if bix < 0 or bix > 7:
				logging.error("invalid bit index")
				return False

			bv = int.from_bytes(byteVal, signed=False)

			ival = 1 if value != 0 else 0
			nbv = setBit(bv, 7-bix, ival)

			nd.SetInputByte(byx, nbv.to_bytes())

		return True

	def run(self):
		# if self.rrBus is None:
		# 	logging.info("Unable to connect - port not set")
		# 	return

		logging.info("railroad bus thread starting")
		self.forever = True

		while True:
			if not self.forever:
				break

			if not self.connected:
				time.sleep(1)
				continue

			# address = self.rrBus.recv(1)
			addr = self.rrBus.recvAddress()

			if not self.forever:
				break
			if not self.connected:
				continue

			if addr is None:
				logging.error("no address received")
				self.rrBus.resetInputBuffer()  #  clear out input buffer
				continue

			# addr = int.from_bytes(address[0], signed=False)
			nd = self.nodeMap.get(addr, None)
			if nd is None:
				logging.error("Unknown address: %x" % addr)
				self.rrBus.resetInputBuffer()  # clear out input buffer
				continue

			if not self.forever:
				break
			if self.rrBus is None:
				continue

			rv = nd.Exchange()

			if not self.forever:
				break
			if self.rrBus is None:
				continue

			if rv is not None:
				cb, ob, ib = rv
				if len(cb) > 0:
					cmd = {"updatebits": {"address": addr, "obytes": [b for b in ob], "bits": cb}}
					self.parent.UpdateBits(cmd)
				if len(ib) != 0:
					cmd = {"updateibytes": {"address": addr, "ibytes": [b for b in ib]}}
					self.parent.UpdateInputBytes(cmd)

		logging.info("railroad bus thread exiting")
