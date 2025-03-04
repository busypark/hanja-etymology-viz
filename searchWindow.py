import tkinter as tk

# binded to F3 on visualize.connectEvents
def open_search_window(event=None):
    root = tk.Tk()
    root.withdraw() # 임시 창 생성해놓고 숨김
    
    ''' searchWindow 설정 '''
    searchWindow = tk.Toplevel()
    searchWindow.title("한자 검색")
    searchWindow.geometry("400x300+700+400")
        
    ## grid()를 사용하여 전체 레이아웃 구성
    searchWindow.columnconfigure(0, weight=1)  # 왼쪽 영역 (entry, listbox1)
    searchWindow.columnconfigure(1, weight=1)  # 오른쪽 영역 (listbox2)
    searchWindow.rowconfigure(1, weight=1)  # listbox1과 listbox2가 창 크기에 맞게 조정됨
    
    ## 창 닫으면서 임시 창도 없애기
    def close(event=None):
        searchWindow.destroy()
        root.quit()
    
    ## X 버튼 눌러서 닫힐 때
    searchWindow.protocol("WM_DELETE_WINDOW", close)
    
    ## ESC 누르면 닫음
    searchWindow.bind("<Escape>", close)
    
    # 검색 입력 칸
    entrySearch = tk.Entry(searchWindow)
    entrySearch.grid(row=0, column=0, columnspan=2, sticky="ew", padx=5, pady=5)  # 좌우 전체 차지
    
    ## 입력칸에서 Enter 누르면 입력값 출력 및 창 닫기
    def on_entrySearch_enter(event):
        print(entrySearch.get())
        close()
    
    entrySearch.bind("<Return>", on_entrySearch_enter)
    
    ''' 검색 결과 리스트박스 '''
    lbSearch = tk.Listbox(searchWindow)
    lbSearch.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
    lbSearch.config(font=(lbSearch.cget("font"), 14))
    
    ## 리스트 초기화 및 숫자 입력 시 자동 추가 함수
    def update_list(event=None):
        lbSearch.delete(0, tk.END)  # 리스트 초기화
        try:
            num = int(entrySearch.get())
            lbSearch.insert(tk.END, num * 2)
            lbSearch.insert(tk.END, num * 4)
            lbSearch.insert(tk.END, num * 8)
        except ValueError:
            pass  # 숫자가 아니면 무시
    
    entrySearch.bind("<KeyRelease>", update_list)  # 입력이 변경될 때 리스트 업데이트
    
    ## 리스트 아이템 선택 후 Enter 혹은 더블클릭하면 출력 및 창 닫기
    def on_listbox_select(event):
        selected = lbSearch.curselection()
        if selected:
            print(lbSearch.get(selected[0]))
            close()
    
    lbSearch.bind("<Return>", on_listbox_select)
    lbSearch.bind("<Double-Button-1>", on_listbox_select)

    ''' 이전 탐색기록 큐 리스트박스 '''   
    lbPrev = tk.Listbox(searchWindow)
    lbPrev.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
    lbPrev.config(font=(lbPrev.cget("font"), 14))
    
    from status import prev_children
    listPrevChildren = list(prev_children)
    lbPrev.delete(0, tk.END)
    for prev_child in listPrevChildren:
        lbPrev.insert(0, prev_child)
    
    ''' entry 포커스 설정 및 searchWindow 최종 설정, 실행 '''
    entrySearch.focus_set()
    searchWindow.transient()  # 메인 윈도우와 독립적으로 동작
    searchWindow.grab_set()  # 다른 윈도우 클릭 방지
    searchWindow.mainloop()
