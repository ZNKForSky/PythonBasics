import subprocess
import csv
import os
import collections
from datetime import datetime

# ================= 配置区域 =================
# 统计开始时间，可自行修改
SINCE_DATE = "2025-01-01"
# 输出文件名
OUTPUT_FILE = "git_stats_2025.csv"
# ===========================================

def get_git_stats():
    # Git 命令：获取作者、提交哈希、以及文件变动详情
    # 格式：COMMIT|作者名  (用于区分提交)
    # 之后跟随的是 numstat 的输出：新增行 删除行 文件路径
    cmd = [
        'git', 'log',
        f'--since={SINCE_DATE}',
        '--pretty=format:COMMIT|%aN',
        '--numstat',
        '.'  # 限制在当前目录
    ]

    try:
        # 执行命令并获取输出，指定 utf-8 编码以防中文乱码
        result = subprocess.check_output(cmd, encoding='utf-8', errors='ignore')
    except Exception as e:
        print(f"执行 Git 命令出错: {e}")
        return None

    # 数据结构：{作者: {提交数, 新增, 删除, 文件集合, 文件类型计数}}
    stats = collections.defaultdict(lambda: {
        'commits': 0,
        'added': 0,
        'deleted': 0,
        'files': set(),
        'exts': collections.Counter()
    })

    current_author = None

    for line in result.splitlines():
        line = line.strip()
        if not line:
            continue

        # 解析提交行
        if line.startswith('COMMIT|'):
            current_author = line.split('|')[1]
            stats[current_author]['commits'] += 1
            continue

        # 解析变动行 (格式: added deleted filename)
        parts = line.split(maxsplit=2)
        if len(parts) == 3 and current_author:
            add, sub, filename = parts
            
            # 处理二进制文件（git log 显示为 - -）
            if add == '-': add = 0
            if sub == '-': sub = 0

            stats[current_author]['added'] += int(add)
            stats[current_author]['deleted'] += int(sub)
            stats[current_author]['files'].add(filename)
            
            # 提取文件后缀
            _, ext = os.path.splitext(filename)
            if ext:
                stats[current_author]['exts'][ext] += 1
            else:
                stats[current_author]['exts']['no_ext'] += 1

    return stats

def save_to_csv(stats):
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        # 写入表头
        writer.writerow(['人员', '提交次数', '新增行数', '删除行数', '文件数', '文件类型分布'])

        # 排序：默认按提交次数降序
        sorted_authors = sorted(stats.items(), key=lambda x: x[1]['commits'], reverse=True)

        for author, data in sorted_authors:
            # 格式化文件类型分布字符串，例如: .java(10), .xml(5)
            ext_str = ", ".join([f"{k}({v})" for k, v in data['exts'].most_common()])
            
            writer.writerow([
                author,
                data['commits'],
                data['added'],
                data['deleted'],
                len(data['files']), # 统计去重后的文件数量
                ext_str
            ])
    
    print(f"统计完成！结果已保存为: {os.path.abspath(OUTPUT_FILE)}")

if __name__ == '__main__':
    print(f"正在统计 {SINCE_DATE} 至今的数据，请稍候...")
    data = get_git_stats()
    if data:
        save_to_csv(data)
