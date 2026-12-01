def binary_representation_16bit_unsigned(v: int) -> str:
    """
    Assume `v` is in the range [0, 65535]. Return its binary representation as a string of
    length 16, where each character is either '0' or '1'.
    """
    binary_list = []

    for _ in range(16):
        if v != 0:
            ind = v % 2
            devide_result = (v - ind) // 2
            v = devide_result
            binary_list.append(ind)
    a = "".join(map(str, binary_list))
    rev = a[::-1]
    return rev.rjust(16, "0")


def binary_representation_16bit_unsigned2(v: int) -> str:
    digits = [None] * 16
    for i in range(16):
        digit = v % 2
        v //= 2
        digits[15 - i] = str(digit)
    return "".join(digits)


def binary_representation_16bit_signed(v: int) -> str:
    """
    Assume `v` is in the range [-32768, 32767]. Return its binary representation as a string of
    length 16, where each character is either '0' or '1'. The negative values uses two's complement format.
    """
    return "0000000000000000"


def binary_representation_32bit_float(v: float) -> str:
    integer_part_stri = ""
    while True :
        n = int(v) % 2 
        v = int(v) // 2
        integer_part_stri += str(n)
        if v == n:
            break
    print(integer_part_stri)
    fractionnal_part = v - int(v)
    fractionnal_part_str = ""
    while True :
        n =  fractionnal_part * 2
        if n < 1  and n != 0.0 :
            fractionnal_part_str += "0"
            fractionnal_part = n
        elif n > 1 :
            fractionnal_part_str += "1"
            fractionnal_part = n - 1
        elif n == 1 :
            fractionnal_part_str += "1"
            break
        else:
            fractionnal_part_str += "0"
            break
      
    print(fractionnal_part_str)       
    
    float_to_binari = f"+{integer_part_stri[::-1]}.{fractionnal_part_str[::-1]}"       
    if v < 0:
        float_to_binari = f"-{integer_part_stri[::-1]}.{fractionnal_part_str[::-1]}"

    print(float_to_binari)
    float_to_binari_fix = float_to_binari.replace(".", "")
    print(float_to_binari_fix)
    float_to_binari_refix = float_to_binari_fix[2:]
    print(float_to_binari_refix)
    n = float_to_binari.index(".") - 2
    n += 127
    stri_n = ""
    while True:
        ind = n % 2 
        n = (n - ind) // 2
        stri_n += str(ind)
        if n == ind:
            break
    reverse_stri_n = stri_n[::-1].rjust(8,("0"))
    print(reverse_stri_n)
    str_v_bin = ""
    if v < 0:
        str_v_bin = f"1{reverse_stri_n}{float_to_binari_refix}"
    else:
        str_v_bin = f"0{reverse_stri_n}{float_to_binari_refix}"
    
    str_v_binary_32 = str_v_bin.ljust(32,"0")     
    print(str_v_binary_32)
binary_representation_32bit_float(1.0)