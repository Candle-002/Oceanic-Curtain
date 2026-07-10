import shutil, os, sys

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '窗帘海洋-web(3)', 'static')
INDEX = os.path.join(BASE, 'index.html')
BACKUP = os.path.join(BASE, 'index_backup.html')


def read_index():
    with open(INDEX, 'r', encoding='utf-8') as f:
        return f.read()


def write_index(content):
    with open(INDEX, 'w', encoding='utf-8') as f:
        f.write(content)


def fix_halfW():
    """将 halfW 腰鼓形分布替换为固定值 0.50"""
    content = read_index()
    lines = content.split('\n')
    start = end = -1
    for i, line in enumerate(lines):
        if 'let halfW;' in line:
            start = i
        if start >= 0 and line.strip().startswith('}'):
            end = i
            break
    if start >= 0 and end >= 0:
        lines[start:end+1] = ['      let halfW = 0.50;']
        write_index('\n'.join(lines))
        print('OK: halfW replaced with 0.50')
    else:
        print('ERROR: halfW block not found')


def fix_halfW2():
    """将 halfW 从 0.50 改为 0.53"""
    content = read_index()
    if 'let halfW = 0.50;' in content:
        content = content.replace('let halfW = 0.50;', 'let halfW = 0.53;')
        write_index(content)
        print('OK: halfW changed to 0.53')
    else:
        print('ERROR: could not find halfW = 0.50')


def fix_extraHeight():
    """将 extraHeight 从 0.20 改为 0.35"""
    content = read_index()
    if 'const extraHeight = H * 0.20;' in content:
        content = content.replace('const extraHeight = H * 0.20;', 'const extraHeight = H * 0.35;')
        write_index(content)
        print('OK: extraHeight changed from 0.20 to 0.35')
    else:
        print('ERROR: could not find extraHeight = 0.20')


def revert():
    """从 backup 恢复 index.html"""
    if os.path.exists(BACKUP):
        shutil.copy2(BACKUP, INDEX)
        print('OK: reverted to backup')
    else:
        print('ERROR: backup not found')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('用法: python fix.py [halfW|halfW2|extraHeight|revert]')
        sys.exit(1)
    cmd = sys.argv[1]
    cmds = {'halfW': fix_halfW, 'halfW2': fix_halfW2, 'extraHeight': fix_extraHeight, 'revert': revert}
    if cmd in cmds:
        cmds[cmd]()
    else:
        print(f'未知命令: {cmd}')
        print(f'可用: {", ".join(cmds.keys())}')
