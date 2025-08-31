import tkinter as tk


def demonstrate_error():
    """演示产生错误的情况"""
    root = tk.Tk()
    root.title("错误演示")
    root.geometry("400x300")

    label = tk.Label(root, text="点击按钮查看错误", font=("Arial", 12))
    label.pack(pady=20)

    def create_error():
        """创建错误：使用字符串而不是函数引用"""
        # 错误用法：使用字符串作为回调函数
        root.after(1000, "start_countdown")  # 这里会产生错误！
        label.config(text="已安排错误回调，1秒后报错")

    tk.Button(root, text="触发错误", command=create_error).pack(pady=10)
    tk.Button(root, text="关闭窗口", command=root.destroy).pack(pady=10)

    root.mainloop()


def demonstrate_correct():
    """演示正确用法"""
    root = tk.Tk()
    root.title("正确用法演示")
    root.geometry("400x300")

    label = tk.Label(root, text="正确使用after方法", font=("Arial", 12))
    label.pack(pady=20)

    after_ids = []  # 存储after ID

    def start_countdown(seconds=5):
        """正确的倒计时函数"""
        if seconds > 0:
            label.config(text=f"倒计时: {seconds}秒")
            # 正确用法：使用函数引用，而不是字符串
            after_id = root.after(1000, lambda: start_countdown(seconds - 1))
            after_ids.append(after_id)
        else:
            label.config(text="倒计时完成！", fg="green")
            cleanup_countdown()

    def cleanup_countdown():
        """清理after回调"""
        for after_id in after_ids:
            root.after_cancel(after_id)
        after_ids.clear()
        label.config(text="已清理所有计时器", fg="blue")

    def proper_usage():
        """正确使用after方法"""
        cleanup_countdown()  # 先清理旧的
        label.config(text="开始正确倒计时...")
        start_countdown(5)

    def improper_usage():
        """错误使用after方法"""
        try:
            # 错误用法：使用字符串作为回调
            root.after(1000, "nonexistent_function")
            label.config(text="已安排错误回调，会报错", fg="red")
        except Exception as e:
            label.config(text=f"错误: {e}", fg="red")

    tk.Button(root, text="正确使用after", command=proper_usage).pack(pady=5)
    tk.Button(root, text="错误使用after", command=improper_usage).pack(pady=5)
    tk.Button(root, text="清理计时器", command=cleanup_countdown).pack(pady=5)
    tk.Button(root, text="关闭窗口", command=root.destroy).pack(pady=5)

    root.mainloop()


def demonstrate_window_close_error():
    """演示窗口关闭时产生的错误"""
    root = tk.Tk()
    root.title("窗口关闭错误演示")
    root.geometry("400x300")

    label = tk.Label(root, text="启动倒计时后直接关闭窗口", font=("Arial", 12))
    label.pack(pady=20)

    after_ids = []

    def start_countdown(seconds=10):
        if seconds > 0:
            label.config(text=f"运行中: {seconds}秒")
            after_id = root.after(1000, lambda: start_countdown(seconds - 1))
            after_ids.append(after_id)
        else:
            label.config(text="完成")

    def start_without_cleanup():
        """启动但不设置清理，然后关闭窗口会产生错误"""
        start_countdown(5)
        label.config(text="倒计时已启动，现在关闭窗口会报错")

    tk.Button(root, text="启动倒计时(不清理)", command=start_without_cleanup).pack(pady=10)
    tk.Button(root, text="关闭窗口", command=root.destroy).pack(pady=10)

    root.mainloop()


def demonstrate_proper_cleanup():
    """演示正确的清理方法"""
    root = tk.Tk()
    root.title("正确清理演示")
    root.geometry("400x300")

    label = tk.Label(root, text="正确的资源清理", font=("Arial", 12))
    label.pack(pady=20)

    after_ids = []

    def start_countdown(seconds=5):
        if seconds > 0:
            label.config(text=f"倒计时: {seconds}秒")
            after_id = root.after(1000, lambda: start_countdown(seconds - 1))
            after_ids.append(after_id)
        else:
            label.config(text="完成", fg="green")
            cleanup()

    def cleanup():
        """正确的清理函数"""
        for after_id in after_ids:
            root.after_cancel(after_id)
        after_ids.clear()
        label.config(text="所有计时器已清理", fg="blue")

    def on_closing():
        """窗口关闭时的正确处理"""
        cleanup()
        root.destroy()

    # 设置窗口关闭时的处理
    root.protocol("WM_DELETE_WINDOW", on_closing)

    tk.Button(root, text="启动倒计时", command=lambda: start_countdown(5)).pack(pady=5)
    tk.Button(root, text="手动清理", command=cleanup).pack(pady=5)
    tk.Button(root, text="关闭窗口(正确)", command=on_closing).pack(pady=5)

    root.mainloop()


# 主菜单
def main():
    root = tk.Tk()
    root.title("Tkinter after 错误演示")
    root.geometry("500x400")

    label = tk.Label(root, text="选择要演示的场景:", font=("Arial", 14))
    label.pack(pady=20)

    tk.Button(root, text="1. 演示错误产生", command=demonstrate_error, width=20).pack(pady=5)
    tk.Button(root, text="2. 演示正确用法", command=demonstrate_correct, width=20).pack(pady=5)
    tk.Button(root, text="3. 窗口关闭错误", command=demonstrate_window_close_error, width=20).pack(pady=5)
    tk.Button(root, text="4. 正确清理方法", command=demonstrate_proper_cleanup, width=20).pack(pady=5)
    tk.Button(root, text="退出", command=root.destroy, width=20).pack(pady=20)

    root.mainloop()


if __name__ == "__main__":
    main()