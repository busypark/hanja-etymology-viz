from file_management import hanja_csv
from draw_entity import drawNode, drawDescription, drawChildren, drawEdge
from searchWindow import open_search_window
import matplotlib.pyplot as plt
import networkx as nx
import status
import constants

# plt 마우스이벤트 설정
def connectEvents():
    gcf = plt.gcf()
    
    # plt 마우스이벤트 연결
    from plt_mouseEvents import on_motion, on_press, on_release, on_resize, on_zoom
    gcf.canvas.mpl_connect("scroll_event", on_zoom)
    gcf.canvas.mpl_connect("resize_event", on_resize)
    gcf.canvas.mpl_connect('button_press_event', on_press)
    gcf.canvas.mpl_connect('motion_notify_event', on_motion)
    gcf.canvas.mpl_connect('button_release_event', on_release)
    gcf.canvas.mpl_connect("key_press_event", lambda event: open_search_window() if event.key == "f3" else None)

# plt 초기화
def init_plt():
    # plt 툴바 제거, 가장 처음에 해야 함
    plt.rcParams["toolbar"] = "none"
    
    # plt 폰트설정(한자 지원하도록)
    from matplotlib.font_manager import FontProperties
    plt.rc('font', family=FontProperties(fname=constants.font_path).get_name())
    plt.rcParams['axes.unicode_minus'] = False
    
# G에 기본적인 노드/엣지 등록 : 주어진 uC의 조상들만 반영
def extract_G(uC: str):
    G = nx.DiGraph()
    
    from ast import literal_eval
    def enroll_recursively(G: nx.DiGraph, uC: str):
        if uC not in hanja_csv.index:
            return
        G.add_node(uC)
        
        rootGroup = literal_eval(hanja_csv.loc[uC, "rootGroup"])
        for pr_uC in rootGroup:
            G.add_edge(uC, pr_uC)
            enroll_recursively(G, pr_uC)  
    enroll_recursively(G, uC)

    return G
   
# layout 적용하여 node 좌표목록 획득, plt에 보이지 않게 등록
def getPositions(G: nx.DiGraph):
    pos = nx.drawing.nx_agraph.graphviz_layout(G, prog="dot")
    nx.draw(G, with_labels=False, pos=pos, node_size=200, node_color='none')
    
    return pos

# Node, Description, Edge, Children 출력
def drawNDEC(G: nx.DiGraph, pos: dict):
    # plt에 노드 출력
    for n in G.nodes:
        nodeBox = drawNode(pos[n], n)
        drawDescription(nodeBox)
    
    # plt에 엣지 출력
    for e in G.edges:
        drawEdge(pos[e[0]], pos[e[1]])
    
    # plt에 children 출력
    status.updateChildren()
    drawChildren()
    
def init_plt_after(pos: dict):
    # plt 배경색 설정
    plt.gcf().set_facecolor(constants.rgbs_bg)
    
    # plt 창 이름 변경
    status.setWindowName()
        
    # 자동으로 시야 조정
    x_values, y_values = zip(*pos.values())
    plt.xlim(min(x_values) - constants.xpad, max(x_values) + constants.xpad)
    plt.ylim(min(y_values) - constants.ybotpad, max(y_values) + constants.ytoppad)

def visualize():
    init_plt()
    
    uC = status.childest
    
    G = extract_G(uC)
            
    pos = getPositions(G)
    
    drawNDEC(G, pos)
    
    init_plt_after(pos)


