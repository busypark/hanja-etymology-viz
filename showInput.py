import tkinter as tk

def get_input():
    def on_ok():
        """OK 버튼을 누르거나 Enter 키를 입력했을 때 실행"""
        global value1, value2
        value1 = entry1.get()  # 첫 번째 입력값 저장 (고정값 "xx")
        value2 = entry2.get()  # 두 번째 입력값 저장
        root.destroy()  # 창 닫기

    def on_enter(event):
        """Enter 키를 눌렀을 때 OK 버튼과 동일한 동작 수행"""
        on_ok()

    def on_close():
        """창을 닫을 때 기본값 반환"""
        global value1, value2
        value1, value2 = "xx", ""  # 기본값 설정
        root.destroy()  # 창 닫기
        
    def on_escape(event):
        on_close()

    root = tk.Tk()
    root.title("입력 창")

    # 창의 크기 설정
    window_width = 300
    window_height = 150

    # 화면의 중앙 좌표 계산
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x_position = (screen_width // 2) - (window_width // 2)
    y_position = (screen_height // 2) - (window_height // 2)

    # 창의 위치 설정 (중앙 배치)
    root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")

    # 창을 닫을 때 기본값을 반환하도록 설정
    root.protocol("WM_DELETE_WINDOW", on_close)

    tk.Label(root, text="첫 번째 값:").grid(row=0, column=0, padx=10, pady=5)
    entry1 = tk.Entry(root)
    entry1.insert(0, "xx")  # 기본값 설정
    entry1.config(state="disabled")  # 수정 불가능하도록 설정
    entry1.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(root, text="두 번째 값:").grid(row=1, column=0, padx=10, pady=5)
    entry2 = tk.Entry(root)
    entry2.grid(row=1, column=1, padx=10, pady=5)

    # Enter 키 이벤트 바인딩
    entry2.bind("<Return>", on_enter)
    entry2.bind("<Escape>", on_escape)

    ok_button = tk.Button(root, text="OK", command=on_ok)
    ok_button.grid(row=2, column=0, columnspan=2, pady=10)

    root.mainloop()

    return value1, value2  # 입력값 반환

# 함수 실행
value1, value2 = get_input()
print("입력된 값:")
print("첫 번째:", value1)
print("두 번째:", value2)
