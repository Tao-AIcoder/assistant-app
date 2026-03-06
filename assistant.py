#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def main():
    print("=" * 40)
    print("   主人，我来协助你！")
    print("=" * 40)
    print()
    print("我是你的专属助手，随时准备为你服务。")
    print("有什么需要，请尽管吩咐！")
    print()

    while True:
        user_input = input("请输入指令（输入 'exit' 退出）：").strip()
        if user_input.lower() == 'exit':
            print("再见，主人！期待下次为您服务。")
            break
        elif user_input == "":
            continue
        else:
            print(f"收到指令：「{user_input}」，主人，我正在为您处理...")
            print()

if __name__ == "__main__":
    main()
