# "5bb6" -> 23,478
def hexToint(hex: str):
    return int(hex, 16)

# "5bb6" -> "家"
def uC2C(uC: str):
    return chr(hexToint(uC))

# "家" -> "5bb6"
def C2uC(C: str):
    return format(ord(C), 'x')

# "5bb6" -> 0x5bb6이 한중일 통합한자영역 (4e00 ~ 9fff) 내에 존재하는가? T/F
def uCinRange(hex: str):
    hToi = hexToint(hex)
    return 0x4e00 <= hToi and hToi <= 0x9fff

# 튜플 형태의 rgb값을 "#101010"으로 변환
def rgbTocolor(t):
    return "#{:02x}{:02x}{:02x}".format(t[0], t[1], t[2])

# 주어진 글자를 root로 삼는 children 목록 획득
def getChildren(uC: str):
    children = []
    from file_management import hanja_csv
    for each_uC in hanja_csv.index:
        from ast import literal_eval
        if each_uC != uC and uC in literal_eval(hanja_csv.at[each_uC, "rootGroup"]):
            children.append(each_uC)
            
    return children

hanja_path = r"E:\For Programming\Python\한자 프로그램 Updated\hanja(utf-8).csv"
image_path = r"E:\For Programming\Python\한자 프로그램 Updated\charImages"
font_path = "C:/Windows/Fonts/HanBatang.ttf"  # HanBatang 폰트 경로

num_prev_children = 10

xpad = 100
ytoppad = 80
ybotpad = 60

nodeWidth = 220
nodeHeight= 100

zoom = 0.5
from numpy import ceil
nodeWidth_px = nodeWidth * zoom * 100 / 72
nodeHeight_px = nodeHeight * zoom * 100 / 72

rgb_bg = (43,) * 3
rgb_node_bg = (0,) * 3
rgb_node_edge = (210,) * 3
rgb_node_edge_child = (150, 250, 0)
rgb_node_edge_selected = (250, 100, 0)
rgb_char = (255,) * 3
rgb_edge = (210,) * 3

rgbf_bg = (v / 255 for v in rgb_bg)
rgbf_node_bg = (v / 255 for v in rgb_node_bg)
rgbf_node_edge = (v / 255 for v in rgb_node_edge)
rgbf_node_edge_child = (v / 255 for v in rgb_node_edge_child)
rgbf_node_edge_selected = (v / 255 for v in rgb_node_edge_selected)
rgbf_char = (v / 255 for v in rgb_char)
rgbf_edge = (v / 255 for v in rgb_edge)

rgbs_bg = rgbTocolor(rgb_bg)
rgbs_node_bg = rgbTocolor(rgb_node_bg)
rgbs_node_edge = rgbTocolor(rgb_node_edge)
rgbs_node_edge_child = rgbTocolor(rgb_node_edge_child)
rgbs_node_edge_selected = rgbTocolor(rgb_node_edge_selected)
rgbs_char = rgbTocolor(rgb_char)
rgbs_edge = rgbTocolor(rgb_edge)

