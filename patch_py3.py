# -*- coding: utf-8 -*-
# BugScanTeam GitHack Python3 补丁脚本: 修复 lib/git.py 的 str/bytes 混用
import io

p = "lib/git.py"
s = io.open(p, encoding="utf-8").read()

fixes = [
    (r'''    refs = readorwget("HEAD")[5:-1]''',
     '    refs = readorwget("HEAD")\n    refs = refs.decode(\'utf-8\', \'replace\')[5:-1] if refs else \'refs/heads/master\''),

    (r'''        cache_commits(HEAD_HASH.replace("\n", ""))''',
     '        cache_commits(HEAD_HASH.decode().strip())'),

    (r'''        cache_commits(STASH_HASH.replace("\n", ""))''',
     '        cache_commits(STASH_HASH.decode().strip())'),

    (r'''                if objdata[:4] == 'tree':
                    trees = parse_tree(objdata[objdata.find('\x00') + 1:])''',
     '                if objdata[:4] == b\'tree\':\n                    trees = parse_tree(objdata[objdata.find(b\'\\x00\') + 1:])'),

    (r"""            'commit \d+?\x00tree ([a-z0-9]{40})\n', de_data, re.M | re.S | re.I)""",
     r"""            b'commit \d+?\x00tree ([a-z0-9]{40})\n', de_data, re.M | re.S | re.I)"""),

    (r'''            obj = m.group(1)''',
     '            obj = m.group(1).decode()'),

    (r"""        parents = re.findall('parent ([a-z0-9]{40})\n', de_data, re.M | re.S | re.I)""",
     r"""        parents = [p.decode() for p in re.findall(b'parent ([a-z0-9]{40})\n', de_data, re.M | re.S | re.I)]"""),

    (r'''    assert len(hexsha) == 40, "Incorrect length of sha1 string: %d" % hexsha
    return hexsha''',
     '    assert len(hexsha) == 40, "Incorrect length of sha1 string: %d" % len(hexsha)\n    return hexsha.decode()'),

    (r"""                    data = re.sub('blob \d+\00', '', data)""",
     r"""                    data = re.sub(b'blob \d+\x00', b'', data)"""),

    (r'''                    if byte == "\x00":''',
     r'''                    if byte == b"\x00":'''),

    (r"""            check(set(nuls) == set(['\x00']), "padding contained non-NUL")""",
     r"""            check(all(b == 0 for b in nuls), "padding contained non-NUL")"""),
]

n = 0
for i, (old, new) in enumerate(fixes):
    if old in s:
        s = s.replace(old, new)
        n += 1
    else:
        print("NOT FOUND #%d: %r" % (i + 1, old[:60]))

io.open(p, "w", encoding="utf-8").write(s)
print("applied %d/%d fixes" % (n, len(fixes)))
