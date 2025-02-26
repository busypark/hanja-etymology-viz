import matplotlib.pyplot as plt
import status
from visualize import visualize
from draw_entity import drawChildren, changeNodeSelection, removeChildren, repositionChildren, repositionDescription, repositionAllDescriptions, gcfUpdate, gcaClear

## 휠업/휠다운 이벤트 핸들러
def on_zoom(event):
    gcf = plt.gcf()
    gca = plt.gca()
    
    scale_factor = 1.2 if event.step < 0 else 1/1.2  # 확대: 1.2배, 축소: 1/1.2배

    # 마우스 좌표 (None이면 무시)
    x, y = event.xdata, event.ydata
    if x is None or y is None:
        return  

    # 현재 축 범위 가져오기
    xlim = gca.get_xlim()
    ylim = gca.get_ylim()

    # 새로운 축 범위 계산 (마우스 중심 확대/축소)
    new_xlim = [x - (x - xlim[0]) * scale_factor, x + (xlim[1] - x) * scale_factor]
    new_ylim = [y - (y - ylim[0]) * scale_factor, y + (ylim[1] - y) * scale_factor]

    # 새로운 축 범위 설정
    gca.set_xlim(new_xlim)
    gca.set_ylim(new_ylim)
        
    ## 모든 node 위치 재설정
    repositionAllDescriptions()

    # 화면 갱신
    gcfUpdate()
    
def on_resize(event):
    gca = plt.gca()
    
    ## 모든 node 위치 재설정
    repositionAllDescriptions()
    repositionChildren()

## 마우스 클릭 이벤트 핸들러
def on_press(event):
    """마우스 왼쪽 버튼 클릭 시"""
    if event.button == 1:
        for a in plt.gca().artists:
            if hasattr(a, "type"):
                if a.contains(event)[0]:
                    # node를 클릭했다면 노드 테두리 변경 및 children 변경
                    if a.type == "node":
                        changeNodeSelection(a)
                        removeChildren()
                        drawChildren()
                        
                        return
                    
                    # childnode를 클릭했다면 그것을 중심으로 다시 visualize
                    if a.type == "childnode":
                        from constants import uC2C
                        status.prev_children.append(uC2C(status.childest))                        
                        status.childest = a.unicodeChar
                        status.selected = status.childest
                        gcaClear()
                        visualize()
                        #gcfUpdate()
                        repositionAllDescriptions()
                        plt.draw()
                        
                        return
    
    """마우스 가운데 버튼 클릭 시 시작 위치 저장"""
    global pan_start
    if event.button == 2:  # 가운데 버튼 (scroll button)
        pan_start = event.xdata, event.ydata

## 마우스 이동 이벤트 핸들러
def on_motion(event):
    gca = plt.gca()
    
    """마우스를 이동할 때 그래프 시야를 이동"""
    global pan_start
    if pan_start is None or event.xdata is None or event.ydata is None:
        return

    dx = pan_start[0] - event.xdata
    dy = pan_start[1] - event.ydata

    xlim = gca.get_xlim()
    ylim = gca.get_ylim()

    gca.set_xlim(xlim[0] + dx, xlim[1] + dx)
    gca.set_ylim(ylim[0] + dy, ylim[1] + dy)
    
    plt.draw()  # 화면 업데이트

## 마우스 클릭해제 이벤트 핸들러
def on_release(event):
    """마우스 버튼을 떼면 이동 중지"""
    global pan_start
    if event.button == 2:  # 가운데 버튼
        pan_start = None
        
# 마우스 이동 관련 변수
pan_start = None