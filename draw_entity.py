from file_management import hanja_csv
from matplotlib.offsetbox import AnnotationBbox
import status
import constants
import matplotlib.pyplot as plt

# 노드에 해당하는 img 생성해서 반환, 노드 엣지의 색깔 
from PIL import Image, ImageDraw, ImageFont
def nodeImage(unicodeChar: str, rgb_node_edge: tuple):     
    keyChar = hanja_csv.at[unicodeChar, "keyChar"]
     
    ## 노드별 PIL.Image 셋팅
    img = Image.new("RGB", size=(constants.nodeWidth, constants.nodeHeight), color=constants.rgb_node_bg)        
    draw = ImageDraw.Draw(img)
    
    ## 모든 정사각형 / 직사각형 테두리 출력
    draw.line(xy=[(0, 0), (0, constants.nodeHeight-1), (constants.nodeWidth-1, constants.nodeHeight-1), (constants.nodeWidth-1, 0), (0, 0)], fill=rgb_node_edge, width=5)
    draw.line(xy=[(constants.nodeHeight, 0), (constants.nodeHeight, constants.nodeHeight-1)], fill=rgb_node_edge, width=3)
    draw.line(xy=[(constants.nodeHeight, 40), (constants.nodeWidth, 40)], fill=rgb_node_edge, width=3)
    draw.line(xy=[(160, 40), (160, constants.nodeHeight)], fill=rgb_node_edge, width=3)
    
    ## 좌측 글자 출력
    font = ImageFont.truetype(constants.font_path, size=64, encoding="utf-8")
    draw.text(xy=(19, 3), text=keyChar, font=font, align="center", spacing=0, fill=constants.rgb_char, stroke_width=0.3)

    ## 우측 상단 대표 훈음 출력
    from ast import literal_eval
    dictMP = literal_eval(hanja_csv.loc[unicodeChar, "dictMP"])
    P, M = next(iter(dictMP.items()))
    M = M[0]
    
    font = ImageFont.truetype(constants.font_path, size=18, encoding="utf-8")
    draw.text(xy=(107, 6), text=f"{M} {P}", font=font, align="center", spacing=0, fill=constants.rgb_char, stroke_width=0.3)
    
    ## 우측 하단의 옛날 글자 종류 및 옛날 글자 이미지 출력(갑/금/소) 
    from pandas import isna
    if not isna(hanja_csv.loc[unicodeChar, "selectedImage"]):
        ## 우측 하단의 우측 옛날 글자 종류 출력(갑/금/소)
        sI = hanja_csv.loc[unicodeChar, "selectedImage"]
        font = ImageFont.truetype(constants.font_path, size=36, encoding="utf-8")
        draw.text(xy=(172, 42), text=sI, font=font, align="center", spacing=0, fill=constants.rgb_char, stroke_width=0.3)
    
        ## 우측 하단의 좌측 옛날 글자 이미지 출력 (흑백 반전)
        from os.path import isfile, isdir
        if isdir(constants.image_path + "\\" + keyChar):
            if isfile(constants.image_path + "\\" + keyChar + "\\" + sI + ".png"):
                from PIL import ImageOps
                cImg = Image.open(constants.image_path + "\\" + keyChar + "\\" + sI + ".png")
                cImg = cImg.resize((57, 55))
                cImg = ImageOps.invert(cImg.convert("RGB"))
                img.paste(cImg, (102, 42))
    
    return img

def drawNode(p: tuple[float, float], unicodeChar: str):   
    gca = plt.gca()
    
    ## 노드 이미지 생성, 선택한 노드와 아닌 노드를 색깔 구분
    if status.selected == unicodeChar:
        img = nodeImage(unicodeChar, constants.rgb_node_edge_selected)
    else:
        img = nodeImage(unicodeChar, constants.rgb_node_edge)
        
    ## PIL.Image를 plt.gca에 업로드, 위치도 지정
    from matplotlib.offsetbox import OffsetImage
    nodeBox = AnnotationBbox(offsetbox=OffsetImage(img, zoom=constants.zoom), xy=p, frameon=False)
    nodeBox.type = "node"
    nodeBox.unicodeChar = unicodeChar
    
    gca.add_artist(nodeBox)
    
    return nodeBox

def changeNodeSelection(nodeBox: AnnotationBbox):
    # 선택한 노드와 기존 노드가 같으면 아무 동작할 필요 없음
    if nodeBox.unicodeChar == status.selected:
        return
    
    # 기존 선택 노드 정보 획득
    org_nodeBox: AnnotationBbox = None
    for a in plt.gca().artists:
        if hasattr(a, "type"):
            if a.type == "node":
                if a.unicodeChar == status.selected:
                    org_nodeBox = a
                    break
    if org_nodeBox == None:
        return
    
    # 기존 선택 노드 이미지 수정
    org_nodeBox.offsetbox.set_data(nodeImage(org_nodeBox.unicodeChar, constants.rgb_node_edge))
    
    # 새로운 선택 노드 이미지 수정
    nodeBox.offsetbox.set_data(nodeImage(nodeBox.unicodeChar, constants.rgb_node_edge_selected))
    
    # 선택 정보 변경
    status.selected = nodeBox.unicodeChar
    
    # 선택한 노드의 children 갱신
    status.updateChildren()
    
    # 선택한 노드에 따라 창이름 갱신
    status.setWindowName()
    
    # plt 업데이트
    plt.gcf().canvas.draw_idle()

def drawChildren():
    gca = plt.gca()
    
    childrenPosition = getChildrenPosition(len(status.children))
    for i, child in enumerate(status.children):        
        if len(childrenPosition) <= i:
            break

        ## 노드 이미지 생성
        img = nodeImage(unicodeChar=child, rgb_node_edge=constants.rgb_node_edge_child)
        
        p = childrenPosition[i]
        
        ## PIL.Image를 plt.gca에 업로드, 위치도 지정
        from matplotlib.offsetbox import OffsetImage
        nodeBox = AnnotationBbox(offsetbox=OffsetImage(img, zoom=constants.zoom), xy=p, xycoords='figure fraction', frameon=False)
        nodeBox.type = "childnode"
        nodeBox.unicodeChar = child
        
        gca.add_artist(nodeBox)
        
def removeChildren():
    gca = plt.gca()
    
    for a in gca.artists:
        if hasattr(a, "type"):
            if a.type == "childnode":
                a.remove()

## n개의 children 좌표 획득. 좌하단 기준 0~1 비율 좌표
def getChildrenPosition(n: int):
    gca = plt.gca()
    
    # 픽셀 단위의 크기 얻기
    renderer = plt.gcf().canvas.get_renderer()
    bbox = gca.get_window_extent(renderer)

    width, height = bbox.width, bbox.height
    
    # 픽셀 단위의 포지션 얻기, 좌하단부터 위로 쭉 나열하다가 꽉 차면 우하단부터 위로..
    pos = []
    yi = 0
    for yi in range(n):
        y = constants.nodeHeight_px * (yi + 0.5)
        if y + 0.5 * constants.nodeHeight_px >= height:
            break
        pos.append((constants.nodeWidth_px / 2, y))
        
    for rest_yi in range(yi, n):
        y = constants.nodeHeight_px * (rest_yi - yi + 0.5)
        if y + 0.5 * constants.nodeHeight_px >= height:
            break
        pos.append((width - constants.nodeWidth_px / 2, y))
        
    # 전체 화면크기 대비 비율로 환산
    pos = [(p[0] / width, p[1] / height) for p in pos]
    
    return pos

def repositionChildren():
    gca = plt.gca()
    
    childrenPosition = getChildrenPosition(len(status.children))
    i = 0
    for a in gca.artists:
        if a.type == "childnode":
            a.xybox = childrenPosition[i]
            i += 1

def drawDescription(nodeBox: AnnotationBbox):
    ## 파라미터가 node artist가 아니어도 탈락, unicodeChar가 hanja_csv에 없어도 탈락
    if not hasattr(nodeBox, "type") or not hasattr(nodeBox, "unicodeChar"):
        return
    if nodeBox.type != "node" or nodeBox.unicodeChar not in hanja_csv.index:
        return
    
    gca = plt.gca()
    
    ## 텍스트 위치 설정, 노드의 왼쪽 위에 오도록, 텍스트의 위치 기준은 좌하단인 것으로 확인
    pos = gca.transData.transform(nodeBox.xy)
    pos = (pos[0]-72.715, pos[1]+44)
    pos = gca.transData.inverted().transform(pos)
        
    ## 텍스트 25글자 단위로 끊은 후, 표시
    from textwrap import fill as textwrap_fill
    textWrapped = textwrap_fill(text=hanja_csv.at[nodeBox.unicodeChar, "description"], width=25)
    textObj = gca.text(*pos, s=textWrapped, visible=True,
                       fontdict={"size":9, "color":"white"}, bbox={"boxstyle":"square", "ec":(1,1,1), "fc":(0,0,0), "linestyle":"--"})
    
    ## textObjs에 등록
    status.descriptionObjs[nodeBox.unicodeChar] = textObj
    
def repositionDescription(nodeBox: AnnotationBbox):
    uC = nodeBox.unicodeChar
    
    ## hanja_csv에 없거나 textObjs에 없는 글자면 탈락
    if uC not in hanja_csv.index or uC not in status.descriptionObjs:
        return
    
    gca = plt.gca()
    tO = status.descriptionObjs[uC]
    
    ## 텍스트 위치 설정, 노드의 왼쪽 위에 오도록, 텍스트의 위치 기준은 좌하단인 것으로 확인
    pos = gca.transData.transform(nodeBox.xy)
    pos = (pos[0]-72.715, pos[1]+44)
    pos = gca.transData.inverted().transform(pos)
    
    ## 위치 반영
    tO.set_position(pos)
    
def repositionAllDescriptions():
    for a in plt.gca().artists:
        if hasattr(a, "type"):
            if a.type == "node":
                repositionDescription(a)
    
# plt에 엣지 출력
from matplotlib.lines import Line2D
def drawEdge(p_root: tuple[float, float], p_leaf: tuple[float, float]):
    gca = plt.gca()
    
    # 🔹 선분 추가 (기존 artist보다 뒤에 배치, zorder=1)
    line = Line2D(xdata=[p_root[0], p_leaf[0]], ydata=[p_root[1], p_leaf[1]], color=constants.rgbs_edge, linewidth=5, zorder=1)
    gca.add_artist(line)  # 선을 추가
    
def gcfUpdate():
    plt.gcf().canvas.draw_idle()
    
# plt.gca 초기화
def gcaClear():
    plt.gca().clear()
    status.descriptionObjs.clear()
    