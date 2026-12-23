# ============================================================
# Day 7 作业：继承 + 类属性/类方法 + 文件 IO + json / csv
# 对应课程：1-32 ~ 1-36（面向对象继承、类属性和方法、文件读写、第六天作业讲解、json/csv）
# 用法：从上往下做。改完 Ctrl+S，再按 Ctrl+Shift+F10 跑当前文件。
# 综合实战：同目录的 day7_student_system.py
# ============================================================

import contextlib
import csv
import functools
import io
import json
import tempfile
import time
from pathlib import Path


# ------------------------------------------------------------
# 练习 1（必做）：装饰器 timer（闭包 + 函数作为参数）
# ------------------------------------------------------------
# def timer(func):
#     """装饰器：调用 func 前记开始时间，调用后打印 "xxx 耗时 0.00 秒"，
#     并返回 func 原本的返回值。
#
#     要求：
#       - 用 functools.wraps(func) 保留原函数名字（自检会检查 __name__）
#       - 打印内容包含函数名和"耗时"两个字即可
#       - 用 time.time() 取时间
#
#     提示：
#       - 装饰器 = 一个接收函数、返回新函数的函数
#       - 新函数里：调用前记时间，调用原函数拿到结果，调用后打印耗时（函数名从哪里取？）
#       - 用 functools.wraps 保留原函数信息；返回内层函数时不要加括号
#
#     例：
#         @timer
#         def add(a, b): return a + b
#         add(2, 3) -> 5
#     """
#     raise NotImplementedError("练习1 timer 还没写")
import functools
import time
def timer(func):
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        start=time.time()
        result=func(*args,**kwargs)
        cost=time.time()-start
        print(f"{func.__name__}耗时{cost:.2f}")
        return  result
    return wrapper
@timer
def add(a,b):
    return a+b
print(add(2,3))
print(add.__name__)
# ------------------------------------------------------------
# 练习 2（必做）：文本文件读写
# ------------------------------------------------------------
# def write_lines(path, lines):
#     """把 lines（字符串列表）逐行写入 path。
#
#     要求：覆盖旧文件、utf-8 编码、每行以换行结尾；返回写入的行数。
#     例：write_lines(p, ["a", "b"]) -> 2，文件内容应为 "a\nb\n"
#     """
#     raise NotImplementedError("练习2 write_lines 还没写")
#
#
# def read_lines(path):
#     """读文件，返回去掉换行符的字符串列表；文件不存在返回 []。
#
#     例：文件内容 "a\nb\n" -> ["a", "b"]；文件不存在 -> []
#     """
def write_lines(path,lines):
    with open(path,"w",encoding="utf-8") as f:
        for line in lines:
            f.write(line +"\n")
    return len(lines)
def read_lines(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [line.rstrip("\n") for line in f]
    except FileNotFoundError:
        return []



# ------------------------------------------------------------
# 练习 3（必做）：json 读写
# ------------------------------------------------------------
import json
def save_json(path, data):
    """把 data 以 JSON 写入 path（中文不转义、缩进 2）。返回 None。

    提示：用 json.dump 把对象写入文件；中文不转义、缩进 2；文件用 utf-8 打开。
    """
    with open(path,"w", encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False, indent=2)
def load_json(path):
    """读取 JSON 文件并返回对象；文件不存在返回 None。"""
    try:
        with open(path,"r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None



# ------------------------------------------------------------
# 练习 4（必做）：csv 读写作测试用例表
# ------------------------------------------------------------
# def export_cases(path, cases):
#     """把用例字典列表写入 CSV，返回写入条数。
#
#     要求：utf-8-sig（Excel 直接打开不乱码）、newline=""、表头取第一个字典的键顺序。
#     cases 例：[{"id": 1, "title": "登录成功", "priority": "P0"}, ...]
#
#     提示：用 csv.DictWriter 写字典列表；先写表头（字段名从第一个字典的键取），再写行。
#     """
#     raise NotImplementedError("练习4 export_cases 还没写")


import csv
def export_cases(path, cases):
    fieldnames = list(cases[0].keys())
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cases)
    return len(cases)

# def import_cases(path):
#     """读 CSV，返回用例字典列表（所有值都是字符串）。
#
#     提示：用 csv.DictReader 读文件，返回字典列表；编码用 utf-8-sig。
#     """
#     raise NotImplementedError("练习4 import_cases 还没写")
def import_cases(path):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)

# ------------------------------------------------------------
# 练习 5（必做）：类属性 / 类方法 / 静态方法
# ------------------------------------------------------------
class Student:
    """学生类：类属性 + 类方法 + 静态方法 + 实例方法。

    要求：
      - 类属性 school = "黑马"（已写）
      - __init__(self, name, score)：保存 self.name、self.score
      - is_pass(self)：score >= 60 返回 True，否则 False
      - to_dict(self)：返回 {"name": ..., "score": ...}
      - from_dict(cls, data)：类方法，用字典创建 Student 并返回
      - @staticmethod description()：返回 "学生信息"
      - @classmethod change_school(cls, name)：把类属性 school 改成 name

    例：Student.from_dict({"name": "李四", "score": 70}).to_dict()
           -> {"name": "李四", "score": 70}
    """
class Student:
    school = "黑马"

    def __init__(self, name, score):
        self.name=name
        self.score=score

    def is_pass(self):
        return self.score>=60

    def to_dict(self):
        return {"name":self.name,"score":self.score}

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"],data["score"])

    @staticmethod
    def description():
        return "学生信息"

    @classmethod
    def change_school(cls, name):
        cls.school=name


# ------------------------------------------------------------
# 演示
# ------------------------------------------------------------
def demo():
    print("文件读写三件事：open -> 读/写 -> 关闭（with 语句自动关）。")
    print("json：保存结构化的列表/字典；csv：表格数据，Excel 能直接打开。")
    print("装饰器一句话：函数的函数，给函数加功能，不改原函数代码。")


# ------------------------------------------------------------
# 自检（不用改，直接跑）
# ------------------------------------------------------------
def _check(title, got, want):
    ok = got == want
    print(f"{'✅' if ok else '❌'} {title}：期望 {want!r}，实际 {got!r}")
    return ok


def _safe(title, fn, want):
    try:
        return _check(title, fn(), want)
    except NotImplementedError:
        print(f"⬜ {title}：还没开始写")
        return False
    except Exception as e:
        print(f"❌ {title}：代码报错了 -> {type(e).__name__}: {e}")
        return False


def _timer_test():
    @timer
    def add(a, b):
        return a + b

    with contextlib.redirect_stdout(io.StringIO()):
        result = add(2, 3)
    return result, add.__name__


def _lines_roundtrip():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "a.txt"
        n = write_lines(p, ["a", "b"])
        return n, read_lines(p)


def _lines_missing():
    with tempfile.TemporaryDirectory() as d:
        return read_lines(Path(d) / "nope.txt")


def _json_roundtrip():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "d.json"
        data = {"students": [{"name": "张三", "score": 88.5}]}
        save_json(p, data)
        return load_json(p)


def _json_missing():
    with tempfile.TemporaryDirectory() as d:
        return load_json(Path(d) / "nope.json")


def _csv_roundtrip():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "cases.csv"
        cases = [
            {"id": 1, "title": "登录成功", "priority": "P0"},
            {"id": 2, "title": "密码错误", "priority": "P1"},
        ]
        n = export_cases(p, cases)
        return n, import_cases(p)


def _school_test():
    old = Student.school
    try:
        Student.change_school("测试学院")
        return Student.school
    finally:
        Student.change_school(old)


def self_check():
    print("=" * 52)
    print("Day 7 自检")
    print("=" * 52)

    passed = 0
    passed += _safe("练习1 timer 返回值和原函数名", _timer_test, (5, "add"))

    passed += _safe("练习2 写两行再读回来", _lines_roundtrip, (2, ["a", "b"]))
    passed += _safe("练习2 文件不存在返回 []", _lines_missing, [])

    passed += _safe("练习3 json 写入再读回",
                    _json_roundtrip, {"students": [{"name": "张三", "score": 88.5}]})
    passed += _safe("练习3 json 不存在返回 None", _json_missing, None)

    passed += _safe("练习4 csv 写 2 条再读回",
                    _csv_roundtrip,
                    (2, [{"id": "1", "title": "登录成功", "priority": "P0"},
                         {"id": "2", "title": "密码错误", "priority": "P1"}]))

    passed += _safe("练习5 Student.to_dict",
                    lambda: Student("张三", 85).to_dict(), {"name": "张三", "score": 85})
    passed += _safe("练习5 Student.from_dict",
                    lambda: Student.from_dict({"name": "李四", "score": 70}).to_dict(),
                    {"name": "李四", "score": 70})
    passed += _safe("练习5 Student.is_pass 及格",
                    lambda: Student("a", 60).is_pass(), True)
    passed += _safe("练习5 Student.is_pass 不及格",
                    lambda: Student("a", 59).is_pass(), False)
    passed += _safe("练习5 Student.description",
                    lambda: Student.description(), "学生信息")
    passed += _safe("练习5 Student.school 默认",
                    lambda: Student.school, "黑马")
    passed += _safe("练习5 Student.change_school",
                    _school_test, "测试学院")

    print("-" * 52)
    print(f"必做部分：{passed} / 13")
    if passed == 13:
        print("🎉 必做全过，Day 7 达标！接着做综合实战 day7_student_system.py。")
    else:
        print("还差一些，先挑最容易的写，跑通了再下一个。")

    print("-" * 52)
    print("综合实战：day7_student_system.py（学生成绩管理系统，JSON 持久化）")


if __name__ == "__main__":
    demo()
    print()
    self_check()
