#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import time

def clear_screen():
    """清屏"""
    os.system('clear' if os.name == 'posix' else 'cls')

def print_header():
    """打印标题"""
    print("=" * 40)
    print("         👨‍👩‍👧‍👦 父母性别预测")
    print("=" * 40)

def print_menu():
    """打印菜单"""
    print("\n你想预测谁的性别？")
    print("\n1. 👨 父亲")
    print("2. 👩 母亲")
    print("3. 🚪 退出")
    print("-" * 40)

def show_result(who, gender, emoji):
    """显示预测结果"""
    clear_screen()
    print("=" * 40)
    print("         🔮 预测结果")
    print("=" * 40)
    print(f"\n{emoji} 预计您{who}的性别是：{gender}")
    print("\n" + "=" * 40)
    
    input("\n按回车键返回主菜单...")

def main():
    """主程序"""
    while True:
        clear_screen()
        print_header()
        print_menu()
        
        try:
            choice = input("请输入选项 (1-3): ").strip()
            
            if choice == '1':
                show_result("父亲", "男性", "👨")
            elif choice == '2':
                show_result("母亲", "女性", "👩")
            elif choice == '3':
                clear_screen()
                print("👋 再见！感谢使用父母性别预测工具！")
                break
            else:
                print("\n❌ 无效选项，请输入 1-3")
                time.sleep(1)
                
        except KeyboardInterrupt:
            clear_screen()
            print("\n\n👋 程序已退出，再见！")
            break
        except Exception as e:
            print(f"\n❌ 发生错误：{e}")
            time.sleep(2)

if __name__ == "__main__":
    main()