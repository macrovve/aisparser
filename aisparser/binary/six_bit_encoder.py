from aisparser.binary import BitArray


class SymbolEncoder(object):
    """
    0000000->p
    """
    def __init__(self):
        self.bit_array=BitArray()
        self.pad_bits=0

    def add_val(self,val,bits):
        pass

    def add_string(self,six_bit_string):
        pass

    def append(self):
        pass

    def encode(self):
        for i  in range(0,len(self.bit_array),6):
            ans=0
            self.bit_array[i:i+6]=ans   


    def getPadBits(self):
        pass

    def getPadBits(self):


# todo 取名字
# todo 功能