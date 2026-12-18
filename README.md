# GitHack-py3

[原项目 BugScanTeam/GitHack](https://github.com/BugScanTeam/GitHack) 的 **Python 3 适配版**,用于利用 Web 站点 `.git` 目录泄露漏洞:重建泄露的 Git 仓库,恢复**完整提交历史**,进而通过 `git log` / `git diff` / `git stash` 找回被删除、被暂存的内容。

原项目发布于 Python 2 时代(2020 年后已归档),在移除 Python 2 的新发行版(如 Kali 2025、Python 3.12+)上无法直接运行。本仓库修复了全部 Python 2 → 3 兼容性问题。

## 改动内容(共 15 处)

| 文件 | 数量 | 说明 |
| :-- | :-- | :-- |
| `lib/common.py` | 3 | `import urlparse` → `import urllib.parse as urlparse`;两处 `except IOError, ex:` → `except IOError as ex:` |
| `lib/request.py` | 2 | `import urllib2` → `urllib.request` 别名;`except Exception, e:` → `except Exception as e:` |
| `lib/git.py` | 11 | Python 3 下 `open('rb')` 返回 bytes 导致的 str/bytes 混用问题(HEAD 读取解码、正则与替换加 `b` 前缀、`hexlify()` 解码、NUL 字节比较、index padding 校验等) |

所有改动均记录在 [patch_py3.py](patch_py3.py) 中,可对原版文件复现。

## 测试环境

- Kali 2025.x / Python 3.13 ✓
- Windows 11 / Python 3.14 ✓
- 实测场景:CTFHub 技能树 Git泄露(Log / Stash / Index)

## 用法

```bash
git clone <本仓库地址>
cd GitHack-py3
python3 GitHack.py http://example.com/.git/
cd dist/example.com_80/
git log --oneline
git diff HEAD^
```

> 恢复出的仓库位于 `dist/<域名_端口>/` 目录下,包含完整提交历史。

## 许可证与致谢

- 本工具由 [BugScanTeam](https://github.com/BugScanTeam) 原创,采用 GPL-3.0 许可证(见 [LICENSE](LICENSE)),本仓库保持相同许可证并保留原版权声明。
- Python 3 适配修改详见 `patch_py3.py` 与提交历史。
