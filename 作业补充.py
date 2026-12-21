#day1
# 1. 按照以下格式输出内容到控制台(要求: 分别用两种方法实现)
#    公司名称: 黑马程序员
#    姓名:小明同学
#    职位: 软件测试工程师
#    电话: 400800123456
#    邮箱: xmtx@itheima.com
# gs = "黑马程序员"
# name = "小明同学"
# job = "软件测试工程师"
# phone = "400800123456"
# email = "xmtx@itheima.com"
# print(f"公司名称:{gs}")
# print(f"姓名:{name}")
# print(f"职位:{job}")
# print(f"电话:{phone}")
# print(f"邮箱:{email}")
# # # 方式扩展
# # print(f"公司名称:{gs}\n姓名:{name}\n职位:{job}\n电话:{phone}\n邮箱:{email}\n")
# # # 计算长方形的面积
# # #    要求: 分别获取用户输入的长方形的长和宽的数据, 输出计算结果到控制台
# # #    注意:
# # #    1.不许使用单个字母的变量名!
# # #    2.面积计算需要使用算数运算符
# # length = float(input("长："))
# # width = float(input("宽："))
# # area = length * width
# # print(f"长方形面积是：{area}")
#
# # DAY02作业
#
# # ## 一、要求
#
# #
# # 1. 使用 for 循环, 实现遍历（循环取出元素）列表数据:   ['爱', '我', '中', '华']
# for i in['爱', '我', '中', '华']:
#     print(i)
# # 2. 使用 for 循环结合 range() 输出 10-20 之间所有的整数
# for i in range(1,21):
#     print(i)
# # 3. 使用 for 循环结合 range() 实现 0-100 之间所有奇数的累加和
# sun=0
# for i in range(1,101,2):
#   sun+=i
# print(sun)
#
# # 4. 使用 for 循环计算字符串 ”H-e--l---l--oP---y--t-hon”中有多少个字符  ”-”
# count = 0
# for i in "H-e--l---l--oP---y--t-hon":
#     if i == "-":
#         count += 1
# print(count)
# # 5. 题目要求如下：
# #    1. 现有字符串信息如下: 少小离家老大回,乡音无改鬓毛衰,儿童相见不相识,笑问客从何处来
# #    2. 将该字符串处理后, 按照如下格式输出到控制台:(提示: 可以考虑 split() 方法)
# #    少小离家老大回
# #    乡音无改鬓毛衰
# #    儿童相见不相识
# #    笑问客从何处来
# s = "少小离家老大回,乡音无改鬓毛衰,儿童相见不相识,笑问客从何处来"
# for line in s.split(","):
#     print(line)
# # 6. 定义一个列表,   内容为 "刘备", "男", "双股剑"
# #
# #    ```yacas
# #    要求如下:
# #    1. 在列表的最后添加元素: "字玄德"
# #    2. 在列表的最开始插入元素: "武力值100"
# #    3. 删除元素: "男"
# #    4. 反转列表中所有元素
# #    5. 循环遍历列表中的每个元素
# #    ```
# l = ["刘备", "男", "双股剑"]
# l.append("字玄德")
# l.insert(0,"武力值100")
# l.remove("男")
# l.reverse()
# for item in l:
#     print(item)
# # 7. 手工输入 5 个学生的名字，存储到列表中，然后打印所有学生名字
# #    提示: 先声明空列表, 循环添加学生名字
# import random
# students = []
# for i in range(5):
#     name = input(f"输{i + 1}名字：")
#     students.append(name)
# print("所有学生")
# for name in students:
#     print(name)
# # 8. 在上题的基础上,     如何实现随机获得 1 名学生，打印学生姓名?
# #    提示: 获取列表数据方法/随机数生成方法
# rendom = random.choice(students)
# print("随机学生：", rendom)
# 9. 题目要求如下【该题目暂时跳过】:
#
#    ```yacas
#    # 定义一个字典变量, 内容为 {"id": 10, "name": "周瑜", "age": 30}
#    # 要求: 添加键值对 ”sex”:  ”男”, 再将 age 的值修改为 25, 最后遍历显示字典中所有的键和值
#    ```
#
# 10. 综合题目【该题目暂时跳过】
#
#    ```yacas
#    """
#    需求：
#    参考TPshop项目的登录功能（登录时需要输入用户名、密码、验证码），至少设计3条测试用例
#    要求1：定义变量保存测试数据（包括不同测试数据对应的测试结果）
#    要求2：至少写出3种以上不同的测试数据，例如[{"username": "13800000001", "password": "123456", "code": "8888", "result": "登录成功"},{....}]
#    要求3：遍历测试数据并打印到控制台，数据格式“用户名：xxx 密码：xxx 验证码：xxx 期望结果：xxx”
#    """
#    ```
# ![04-博学谷-文档头图-V1.0.260521](./assets/04-博学谷-文档头图-V1.0.260521.jpg)
#
# # DAY03作业

# 1. 题目要求如下:
#
#    ```yacas
#    # 定义一个字典变量, 内容为 {"id": 10, "name": "周瑜", "age": 30}
#    # 要求: 添加键值对 ”sex”:  ”男”, 再将 age 的值修改为 25, 最后遍历显示字典中所有的键和值
# l = {"id": 10, "name": "周瑜", "age": 30}
# l["sex"] = "男"
# l["age"] = 25
# for key, value in l.items():
#     print(key, value)
# 2. 综合题目

#    参考TPshop项目的登录功能（登录时需要输入用户名、密码、验证码），至少设计3条测试用例
#    要求1：定义变量保存测试数据（包括不同测试数据对应的测试结果）
#    要求2：至少写出3种以上不同的测试数据，例如[{"username": "13800000001", "password": "123456", "code": "8888", "result": "登录成功"},{....}]
#    要求3：遍历测试数据并打印到控制台，数据格式“用户名：xxx 密码：xxx 验证码：xxx 期望结果：xxx”
#    """
#    ```
#
# - **函数相关**
#
# 1. 定义一个函数 my_func(), 函数执行结果为输出 10 行 ”Hello Python”
#
# 2. 定义一个函数 my_test(), 有一个参数 num, 判断参数的值为奇数还是偶数, 奇数函数**返回** False, 偶数函数**返回** True
#
#    ```yacas
#    注意: 要求返回结果, 不是直接打印!
# test= [
#     {"username": "13800000001", "password": "123456", "code": "8888", "result": "登录成功"},
#     {"username": "13800000001", "password": "wrong", "code": "8888", "result": "登录失败"},
#     {"username": "", "password": "123456", "code": "8888", "result": "用户名不能为空"},
#     {"username": "13800000001", "password": "123456", "code": "0000", "result": "验证码错误"},
# ]
# for i in test:
#     print(f"用户名：{i['username']} 密码：{i['password']} 验证码：{i['code']} 期望结果：{i['result']}")
# **题目1：**
#
# 1.定义一个程序员类 Coder ，一个睡觉方法 sleep, 一个幻想方法 imagine, 一个存款属性 money
#
# ```python
# # 要求：
# # 1.要求幻想方法和存款属性为私有方法和私有属性
# # 2.每个方法实现内容可以通过print输出（内容自定义）
# ```
# class Coder:
#     def __init__(self, money=0):
#         self.__money = money
#     def sleep(self):
#         print("睡觉")
#     def __imagine(self):
#         print("幻想")
#     def dream(self):
#         self.__imagine()
#     def work(self):
#         print("写代码")
#     def get_money(self):
#         return self.__money
#     def set_money(self, money):
#         self.__money = money
# coder = Coder(100)
# coder.sleep()
# coder.dream()
# print("存款：", coder.get_money())
# # 2.定义一个菜鸟类 Rookie 继承自程序员类 Coder, **覆盖重写**程序员类中的work 方法, 方法内容自定义
# class Rookie(Coder):
#     def work(self):
#         print("菜鸟")
# r = Rookie()
# r.work()
# # 3.定义一个大神类 God 继承自程序员类 Coder, **扩展重写**程序员类中的 work 方法, 方法内容自定义
# class God(Coder):
#     def work(self):
#         super().work()
#         print("大神")
# g =God()
# g.work()


# **题目 2：图书管理系统中的书籍类**
#
# 设计一个Book类，要求：
#
# - 实例属性：title（书名）、author（作者）、is_borrowed（是否被借出，布尔值）
#
# - 提供公共方法：
#
# - - 获取书籍信息（返回包含书名、作者和借阅状态的字典）
#   - 借阅书籍（如果未被借出则修改状态为已借出，返回成功与否[True成功、False 失败]）
#   - 归还书籍（如果已被借出则修改状态为未借出，返回成功与否[True成功、False 失败]）
class Book:
    def __init__(self, bookname, name):
        self.bookname = bookname
        self.name= name
        self.empty = False
    def get_info(self):
        return {"bookname": self.bookname,"name": self.name,"empty": self.empty,}
    def borrow(self):
        if self.empty:
            return False
        self.empty = True
        return True
    def return_book(self):
        if not self.empty:
            return False
        self.empty = False
        return True
# ### 【提高题：选做】
#
#  1.题目需求如下：
#
# ```python
# """
# 需求：设计 SweetPotato 地瓜类
# 1. 地瓜有两个实例属性：
#     状态 state：初始状态为'生的'
#     烧烤总时间 cooked_time：初始时间为0
# 2. 定义 cook 方法, 形参为 time，传入本次烧烤时间
#     1. 使用 烧烤总时间 对 本次烧烤时间 进行 累加，得到最新烧烤时间
#     2. 根据 烧烤总时间, 设置地瓜的状态：
#         0 <= 烧烤总时间 < 3 ： 生的
#         3 <= 烧烤总时间 < 6 ： 半生不熟
#         6 <= 烧烤总时间 < 8 ： 熟了
#         大于等于8 ： 烤糊了
# 3. 创建对象，调用方法，验证结果
# """
# ```
#
# 2.题目要求如下：