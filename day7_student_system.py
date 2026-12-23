# ============================================================
# Day 7 综合实战：学生成绩管理系统（JSON 持久化）
# 对应课程：1-36（json / csv 文件操作）+ Week 1 收尾
# 数据文件：同目录的 day7_data.json
#   结构：{"students": [{"name": "张三", "score": 88.5}, ...]}
# 用法：改完 Ctrl+S，按 Ctrl+Shift+F10 跑当前文件看自检。
#       （交互式菜单 run_menu 是选做，见文件末尾）
# ============================================================

import json
import tempfile
from pathlib import Path

DATA_PATH = Path(__file__).with_name("day7_data.json")


def load_students(path=DATA_PATH):
    """读 JSON，返回学生字典列表；文件不存在或文件为空返回 []。

    例：day7_data.json 里 {"students": [...]} -> 返回里面的列表
    提示：
      - JSON 顶层是 {"students": [...]}，读出来是字典，取出里面的列表
      - 文件不存在（或为空）时返回 []
    """
    try:
        with open(path,"r",encoding="utf-8")as f:
            data=json.load(f)
    except (FileNotFoundError,json.JSONDecodeError):
        return []
    if not data:
        return []
    return data.get("students",[])


def save_students(students, path=DATA_PATH):
    """把学生列表写入 JSON（中文不转义、缩进 2）。返回 None。

    提示：按文件约定的结构保存（外层要包一层 students），中文不转义、缩进 2。
    """
    with open(path,"w",encoding="utf-8")as f:
        json.dump({"students":students},f,ensure_ascii=False,indent=2)


def _is_number(score):
    return isinstance(score, (int, float)) and not isinstance(score, bool)


def add_student(students, name, score):
    """添加一个学生（就地修改 students 列表）。

    规则：name 去空格后不能为空；score 必须是 0~100 的数字；
          已存在同名（同 name）返回 False；成功返回 True。
    """
    name = name.strip() if isinstance(name, str) else ""
    if not name:
        return False
    if not _is_number(score) or not (0 <= score <= 100):
        return False
    if find_student(students, name) is not None:
        return False

    students.append({"name": name, "score": score})
    return True


def find_student(students, name):
    """返回第一个名字匹配的学生字典；找不到返回 None。"""
    for student in students:
        if student["name"]==name:
            return student
    return None


def update_score(students, name, new_score):
    """修改成绩（就地修改）。

    找不到该学生、或 new_score 不在 0~100 / 不是数字 -> 返回 False；成功返回 True。
    """
    if not _is_number(new_score) or not (0<=new_score<= 100):
        return False
    student=find_student(students, name)
    if student is None:
        return False
    student["score"]=new_score
    return True


def remove_student(students, name):
    """删除学生（就地修改 students 列表）。找不到返回 False，成功返回 True。"""
    for i, student in enumerate(students):
        if student["name"]==name:
            students.pop(i)
            return True
    return False


def average_score(students):
    """返回平均分（保留 2 位小数）；空列表返回 0。"""
    if not students:
        return 0
    return round(sum(s["score"] for s in students)/len(students),2)

def rank_by_score(students):
    """返回按成绩从高到低排序的新列表（不要修改传入的 students）。"""
    return sorted(students,key=lambda s:s["score"],reverse=True)


def run_menu(path=DATA_PATH):
    """（选做）交互式菜单，照着下面做：
       1. 添加学生 -> input 名字、成绩
       2. 查看全部 -> 打印
       3. 修改成绩
       4. 删除学生
       5. 查看平均分
       0. 退出并保存
    每步都调用上面的函数，退出时 save_students(students, path)。
    """
    raise NotImplementedError("选做 run_menu 还没写，不影响自检")


# ------------------------------------------------------------
# 演示
# ------------------------------------------------------------
def demo():
    print("学生成绩管理系统（JSON 持久化）")
    print("数据文件：", DATA_PATH)
    print("自检会用临时目录，不会改你的 day7_data.json。")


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


def _students3():
    return [
        {"name": "张三", "score": 88.5},
        {"name": "李四", "score": 92},
        {"name": "王五", "score": 57.5},
    ]


def _load_missing():
    with tempfile.TemporaryDirectory() as d:
        return load_students(Path(d) / "nope.json")


def _save_load_roundtrip():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "data.json"
        students = [{"name": "张三", "score": 88.5}, {"name": "李四", "score": 92}]
        save_students(students, p)
        return load_students(p)


def _add_ok():
    s = []
    ok = add_student(s, "张三", 88.5)
    return ok, s


def _add_duplicate():
    return add_student(_students3(), "张三", 90)


def _add_bad_name():
    return add_student([], "  ", 80)


def _add_bad_score():
    return add_student([], "赵六", 101)


def _update_ok():
    s = _students3()
    ok = update_score(s, "李四", 95)
    return ok, find_student(s, "李四")["score"]


def _remove_ok():
    s = _students3()
    ok = remove_student(s, "张三")
    return ok, [x["name"] for x in s]


def _rank_order():
    return [x["name"] for x in rank_by_score(_students3())]


def _rank_no_mutate():
    s = _students3()
    before = [dict(x) for x in s]
    rank_by_score(s)
    return s == before


def self_check():
    print("=" * 52)
    print("Day 7 综合实战自检：学生成绩管理系统")
    print("=" * 52)

    passed = 0
    passed += _safe("load_students 文件不存在返回 []", _load_missing, [])
    passed += _safe("save_students + load_students 读写一致",
                    _save_load_roundtrip,
                    [{"name": "张三", "score": 88.5}, {"name": "李四", "score": 92}])

    passed += _safe("add_student 正常添加",
                    _add_ok, (True, [{"name": "张三", "score": 88.5}]))
    passed += _safe("add_student 重复名字返回 False", _add_duplicate, False)
    passed += _safe("add_student 空名字返回 False", _add_bad_name, False)
    passed += _safe("add_student 分数 101 返回 False", _add_bad_score, False)

    passed += _safe("find_student 找到",
                    lambda: find_student(_students3(), "李四"),
                    {"name": "李四", "score": 92})
    passed += _safe("find_student 找不到返回 None",
                    lambda: find_student(_students3(), "不存在"), None)

    passed += _safe("update_score 修改成功", _update_ok, (True, 95))
    passed += _safe("update_score 找不到返回 False",
                    lambda: update_score(_students3(), "不存在", 95), False)
    passed += _safe("update_score 分数 120 返回 False",
                    lambda: update_score(_students3(), "李四", 120), False)

    passed += _safe("remove_student 删除成功", _remove_ok, (True, ["李四", "王五"]))
    passed += _safe("remove_student 找不到返回 False",
                    lambda: remove_student(_students3(), "不存在"), False)

    passed += _safe("average_score 正常", lambda: average_score(_students3()), 79.33)
    passed += _safe("average_score 空列表返回 0", lambda: average_score([]), 0)

    passed += _safe("rank_by_score 从高到低", _rank_order, ["李四", "张三", "王五"])
    passed += _safe("rank_by_score 不修改原列表", _rank_no_mutate, True)

    print("-" * 52)
    print(f"综合实战：{passed} / 17")
    if passed == 17:
        print("🎉 全部通过！Day 7 综合实战达标，Week 1 收尾可以写总结了。")
    else:
        print("还差一些，先挑最容易的写，跑通了再下一个。")

    print("-" * 52)
    print("选做（不影响自检）：把 run_menu() 写出来，实现交互式菜单。")


if __name__ == "__main__":
    demo()
    print()
    self_check()
