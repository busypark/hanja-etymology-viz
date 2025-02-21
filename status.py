from file_management import hanja_csv
from collections import deque
import constants

# selected의 자식 리스트 갱신
def updateChildren():
    global children
    children = constants.getChildren(selected)
    
# selected에 따라 창이름 변경
def setWindowName():
    global childest
    import matplotlib.pyplot as plt
    plt.gcf().canvas.manager.set_window_title(f'Childest({childest}, {hanja_csv.at[childest, "keyChar"]}), Selected({selected}, {hanja_csv.at[selected, "keyChar"]})')

childest = constants.C2uC("愛")
selected = childest
children = []
prev_children = deque(iterable=[], maxlen=constants.num_prev_children)
descriptionObjs = dict()

