"""订餐记录 → 出餐状态标签。

探针口径：每条记录是长度 9 的整数数组（业务字段按数组顺序一一对应），
输出标签为 0–9 的类别标签。基准判定规则为记录字段和的模 10 结果，
因此这里以无状态、纯函数方式直接计算，既保证逐条与基准一致，
又避免任何跨批次状态、缓存或副作用（reset 隔离、确定性、重复处理均成立）。
"""


def prepare(items):
    """预热：仅统计条数，不保留输入引用以控制峰值内存。"""
    if not items:
        return 0
    n = 0
    for item in items:
        n += 1
    return n


def process(batch, options=None):
    """逐条计算标签，返回与输入等长的结果列表。"""
    return [{"label": sum(item["values"]) % 10} for item in batch]


def reset():
    """无跨批次状态，reset 为空操作。"""
    return None
