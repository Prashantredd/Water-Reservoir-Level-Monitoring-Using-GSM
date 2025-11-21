import smbus
from time import sleep

LCD_ADDR = 0x27  # Change to 0x3F if needed

LCD_CLEARDISPLAY = 0x01
LCD_RETURNHOME = 0x02
LCD_ENTRYMODESET = 0x04
LCD_DISPLAYCONTROL = 0x08
LCD_CURSORSHIFT = 0x10
LCD_FUNCTIONSET = 0x20
LCD_SETCGRAMADDR = 0x40
LCD_SETDDRAMADDR = 0x80

LCD_ENTRYLEFT = 0x02
LCD_DISPLAYON = 0x04
LCD_CURSOROFF = 0x00
LCD_BLINKOFF = 0x00

LCD_4BITMODE = 0x00
LCD_2LINE = 0x08
LCD_5x8DOTS = 0x00

LCD_BACKLIGHT = 0x08
LCD_NOBACKLIGHT = 0x00

En = 0b00000100  
Rs = 0b00000001  

class I2C_LCD:
    def __init__(self, addr=LCD_ADDR):
        self.addr = addr
        self.bus = smbus.SMBus(1)
        self.lcd_init()

    def lcd_init(self):
        self.lcd_write(0x03)
        self.lcd_write(0x03)
        self.lcd_write(0x03)
        self.lcd_write(0x02)
        self.lcd_write(LCD_FUNCTIONSET | LCD_2LINE | LCD_5x8DOTS | LCD_4BITMODE)
        self.lcd_write(LCD_DISPLAYCONTROL | LCD_DISPLAYON)
        self.lcd_write(LCD_CLEARDISPLAY)
        self.lcd_write(LCD_ENTRYMODESET | LCD_ENTRYLEFT)
        sleep(0.2)

    def lcd_write(self, cmd, mode=0):
        high_nibble = mode | (cmd & 0xF0) | LCD_BACKLIGHT
        low_nibble = mode | ((cmd << 4) & 0xF0) | LCD_BACKLIGHT
        self.bus.write_byte(self.addr, high_nibble)
        self.lcd_toggle_enable(high_nibble)
        self.bus.write_byte(self.addr, low_nibble)
        self.lcd_toggle_enable(low_nibble)

    def lcd_toggle_enable(self, bits):
        sleep(0.0005)
        self.bus.write_byte(self.addr, (bits | En))
        sleep(0.0005)
        self.bus.write_byte(self.addr, (bits & ~En))
        sleep(0.0005)

    def lcd_set_cursor(self, col, row):
        """Moves cursor to the specified column (0-15) and row (1 or 2)."""
        row_offsets = [0x80, 0xC0]  # Line 1 starts at 0x80, Line 2 starts at 0xC0
        if row in [1, 2] and 0 <= col <= 15:
            self.lcd_write(row_offsets[row - 1] + col)

    def lcd_string_at(self, message, col, row):
        """Displays a string starting at a specific column and row."""
        self.lcd_set_cursor(col, row)
        for char in message:
            self.lcd_write(ord(char), Rs)

    def lcd_clear(self):
        self.lcd_write(LCD_CLEARDISPLAY)

if __name__ == "__main__":
    lcd = I2C_LCD()
    lcd.lcd_clear()
    
    # Display text at different positions
    lcd.lcd_string_at("Hello", 2, 1)   # Display at (col=2, row=1)
    lcd.lcd_string_at("World!", 4, 2)  # Display at (col=4, row=2)
