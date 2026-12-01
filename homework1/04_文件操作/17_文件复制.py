"""
第 17 题：文件复制

题面来源：python/8a8791d0e531079002b5fa2d617f4bab_720.png（第 7 天 · 第二题）
----------------------------------------------------------------------
题目：
    在工作目录下写程序创建一个文件（test.txt），并随机生成 i（由用户指定）行内容
    （包含 ASCII 标准的任意非控制字符）。
    写程序实现该文件的拷贝，拷贝文件命名为 copy_test.txt。
    程序分析：随机使用 random 模块；ASCII 标准字符是什么需要利用搜索引擎；
    参考 Python 语言及其运用。

要求：
    - 用 `random.choice` 从可打印 ASCII（如 `string.printable` 去掉控制字符）生成；
    - 拷贝用 `shutil.copyfile` 或自己逐行读写（建议自己写一遍）；
    - 对比两个文件内容一致。
"""


def solve():
    """TODO: 在这里完成实现（把结果打印出来 / 返回结果）。"""
    raise NotImplementedError("还没写呢，先想清楚思路再动手 :)")


if __name__ == "__main__":
    solve()
