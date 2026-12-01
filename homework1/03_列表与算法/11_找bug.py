"""
第 11 题：找 bug

题面来源：python/1eefd87cf6d4500b8ed2c03c81bbac20_720.png（第六题）
----------------------------------------------------------------------
题目：
    下面这段代码的目的是把 list 中所有的奇数删除，但是这段代码却无法正常运行，
    请你找出来并说明 bug 在哪并且为什么会发生，并进行改正。

        if __name__ == "__main__":
            list = list(range(1000))
            for idx in range(len(list)):
                if list[idx] % 2 == 1:
                    list.pop(idx)

    程序分析：注意 Python 列表的特性：可变（可变对象在遍历中被修改）。

要求：
    - 先在注释里写清楚：为什么 `pop(idx)` 会出错（索引前移 + 遍历范围固定）；
    - 给出至少 2 种正确写法（列表推导式 / 倒序遍历删除 / `while` 循环）；
    - 保留原始 bug 代码作为对照。
"""


def solve():
    """TODO: 在这里完成实现（把结果打印出来 / 返回结果）。"""
    raise NotImplementedError("还没写呢，先想清楚思路再动手 :)")


if __name__ == "__main__":
    solve()
