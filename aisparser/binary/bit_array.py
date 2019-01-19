
class BitArray(object):
    INT_TO_SIXBIT = {
        "0": "000000",
        "1": "000001",
    }

    def __init__(self):
        self.bin_string = ""
        self.length=0
        self.read_ptr=0

    def get_val(self,start, end):
        pass

    def get_read_ptr(self):
        pass

    def append(self,val,bits):
        pass

    @staticmethod
    def int_to_ascii(val):
        pass


    def int_to_six_bit(val):
        pass






    def encode(self, char):
        return "000000"

    def decode(self, str):
        return "P"


