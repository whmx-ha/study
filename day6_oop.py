# ============================================================
# Day 6 作业：面向对象 + 封装 + 继承 / 多态
# 对应课程：1-27 ~ 1-31（面向对象介绍、对象创建调用、三大特征、封装案例、第五天作业讲解）
# 用法：从上往下做。改完 Ctrl+S，再按 Ctrl+Shift+F10 跑当前文件。
# ============================================================


# ------------------------------------------------------------
# 练习 1（必做）：封装计算器类
# ------------------------------------------------------------
# class Calculator:
#     """带记忆的计算器：每次运算更新 self.value（初始 0），并返回新的 value。
#
#     例：
#         c = Calculator()
#         c.add(10)   -> 10
#         c.sub(3)    -> 7
#         c.mul(2)    -> 14
#         c.div(7)    -> 2.0
#         c.div(0)    -> "除数不能为0"（value 保持 2.0 不变）
#         c.reset(); c.get_value() -> 0
#
#     提示：
#       - 把当前值保存在实例属性里，每个运算更新它并返回新值
#       - 除数为 0 时返回提示，且不要改动当前值
#       - reset 把值恢复初始状态，get_value 返回当前值
#     """
class Calculator:
    def __init__(self):
        self.value = 0
    def add(self, x):
        self.value +=x
        return self.value
    def sub(self, x):
        self.value -=x
        return self.value
    def mul(self, x):
        self.value *= x
        return self.value
    def div(self, x):
        if x == 0:
            return "除数不能为0"
        self.value /=x
        return self.value
    def reset(self):
        self.value = 0
    def get_value(self):
        return self.value



# ------------------------------------------------------------
# 练习 2（必做）：银行账户（私有属性 + 主动抛异常）
# ------------------------------------------------------------
# class BankAccount:
#     """银行账户：余额用私有属性 self.__balance 保存，只能通过方法访问。
#
#     规则：
#       __init__(self, balance=0)  初始化余额
#       deposit(amount)    amount <= 0 -> 抛 ValueError("金额必须大于0")；
#                          否则加钱，返回新余额
#       withdraw(amount)   amount <= 0 -> 抛 ValueError("金额必须大于0")；
#                          amount > 余额 -> 抛 ValueError("余额不足")；
#                          否则扣钱，返回新余额
#       get_balance()      返回当前余额
#
#     例：acc = BankAccount(100)
#         acc.deposit(50)   -> 150
#         acc.withdraw(30)  -> 120
#         acc.withdraw(1000) -> 抛 ValueError("余额不足")
#
#     提示：
#       - 余额存进私有属性（类内部用 self.__balance 访问）
#       - 金额不合法时用 raise 抛 ValueError，异常消息按题目要求写
#       - 存取款后返回新余额；思考类外访问私有属性会怎样
#     """
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("金额必须大于0")
        self.__balance += amount
        return self.__balance
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("金额必须大于0")
        if amount > self.__balance:
            raise ValueError("余额不足")
        self.__balance -= amount
        return self.__balance
    def get_balance(self):
        return self.__balance

# ------------------------------------------------------------
# 练习 3（必做）：继承 + 方法重写
# ------------------------------------------------------------
class Animal:
    """动物类（已写好，直接读，不要改）。"""

    def __init__(self, name):
        self.name = name

    def speak(self):
        return "……"

    def intro(self):
        return f"我是{self.name}，{self.speak()}"


class Dog(Animal):
    # """狗：继承 Animal，重写 speak() 让它返回 "汪汪"。不要改 Animal。
    #
    # 例：Dog("旺财").speak() -> "汪汪"
    #     Dog("旺财").intro() -> "我是旺财，汪汪"   # intro 是从父类继承来的
    # """
    def speak(self):
        return "汪汪"



# ------------------------------------------------------------
# 练习 4（必做）：多态
# ------------------------------------------------------------
# def all_speak(animals):
    # """返回每个动物 speak() 的结果组成的列表。
    #
    # 例：all_speak([Dog("旺财"), Animal("小白")]) -> ["汪汪", "……"]
    #
    # 提示：遍历列表，对每个对象调用它自己的 speak()，把结果收集起来；
    #       同样是 a.speak()，不同类的对象表现不同 —— 这就是多态。
    # """
    # raise NotImplementedError("练习4 all_speak 还没写")
def all_speak(Animal):
    result =[]
    for a in Animal:
        result.append(a.speak())
    return result

# ------------------------------------------------------------
# 练习 5（选做）：学生类
# ------------------------------------------------------------
class Student:
    """学生类：
      __init__(self, name, scores)：保存名字和成绩列表
      average(self)：平均分，四舍五入保留 2 位小数；没有成绩返回 0
      highest(self)：最高分；没有成绩返回 None

    例：s = Student("张三", [60, 80, 100])
        s.average() -> 80.0
        s.highest() -> 100
    """

    def __init__(self, name, scores):
        raise NotImplementedError("选做 Student 还没写")

    def average(self):
        raise NotImplementedError

    def highest(self):
        raise NotImplementedError


# ------------------------------------------------------------
# 演示：面向对象一句话
# ------------------------------------------------------------
def demo():
    print("面向对象一句话：把'数据'和'操作数据的方法'打包成类，再用类造对象。")
    print("  class Calculator:   -> 类（图纸）")
    print("  c = Calculator()    -> 对象（按图造出来的东西）")
    print("  c.add(10)           -> 调用对象的方法")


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


def _try(fn):
    """调用 fn；把异常变成字符串返回，方便自检比较。"""
    try:
        return fn()
    except NotImplementedError:
        raise
    except Exception as e:
        return f"{type(e).__name__}:{e}"


def _calc_seq():
    c = Calculator()
    r = (c.add(10), c.sub(3), c.mul(2), c.div(7), c.div(0))
    c.reset()
    return r + (c.get_value(),)


def _bank_seq():
    acc = BankAccount(100)
    return acc.deposit(50), acc.withdraw(30)


def self_check():
    print("=" * 52)
    print("Day 6 自检")
    print("=" * 52)

    passed = 0
    passed += _safe("练习1 Calculator.add(10)",
                    lambda: Calculator().add(10), 10)
    passed += _safe("练习1 Calculator 链式运算",
                    _calc_seq, (10, 7, 14, 2.0, "除数不能为0", 0))

    passed += _safe("练习2 BankAccount 初始余额",
                    lambda: BankAccount(100).get_balance(), 100)
    passed += _safe("练习2 BankAccount 存取", _bank_seq, (150, 120))
    passed += _safe("练习2 BankAccount 余额不足",
                    lambda: _try(lambda: BankAccount(100).withdraw(1000)),
                    "ValueError:余额不足")
    passed += _safe("练习2 BankAccount 金额必须大于0",
                    lambda: _try(lambda: BankAccount(100).deposit(0)),
                    "ValueError:金额必须大于0")

    passed += _safe("练习3 Dog.speak",
                    lambda: Dog("旺财").speak(), "汪汪")
    passed += _safe("练习3 Dog.intro（继承自 Animal）",
                    lambda: Dog("旺财").intro(), "我是旺财，汪汪")
    passed += _safe("练习3 Animal.intro",
                    lambda: Animal("小白").intro(), "我是小白，……")
    passed += _safe("练习4 all_speak 多态",
                    lambda: all_speak([Dog("旺财"), Animal("小白")]),
                    ["汪汪", "……"])

    print("-" * 52)
    print(f"必做部分：{passed} / 10")
    if passed == 10:
        print("🎉 必做全过，Day 6 达标！")
    else:
        print("还差一些，先挑最容易的写，跑通了再下一个。")

    print("-" * 52)
    e1 = _safe("练习5 Student.average",
               lambda: Student("张三", [60, 80, 100]).average(), 80.0)
    e2 = _safe("练习5 Student.highest",
               lambda: Student("张三", [60, 80, 100]).highest(), 100)
    e3 = _safe("练习5 空成绩 average 0",
               lambda: Student("空", []).average(), 0)
    e4 = _safe("练习5 空成绩 highest None",
               lambda: Student("空", []).highest(), None)
    print(f"选做部分：{'通过' if (e1 and e2 and e3 and e4) else '未完成（不影响达标）'}")


if __name__ == "__main__":
    demo()
    print()
    self_check()
