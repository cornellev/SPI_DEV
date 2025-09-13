from machine import Pin, SPI
import time

# SPI as slave (note: limited slave support in MicroPython)
spi = SPI(0, baudrate=1000000, polarity=0, phase=0, 
          sck=Pin(2), mosi=Pin(3), miso=Pin(4))
cs = Pin(5, Pin.IN)

while True:
    if not cs.value():  # CS active low
        # Send data when selected
        data = b"Hello Pi!"
        spi.write(data)
    time.sleep(0.1)