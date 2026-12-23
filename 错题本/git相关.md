# Git 相关

## git pull 报 TLS connect error

### 问题

执行 `git pull --tags origin master` 时失败：

```text
fatal: unable to access 'https://github.com/lmy071/death-note.git/': TLS connect error: error:00000000:lib(0):func(0):reason(0)
```

### 原因

本机开启了 FlClash 系统代理（`127.0.0.1:7890`），但 macOS 自带的 Git 没有自动使用系统代理，而是直连 GitHub；直连时 TLS 握手失败，所以报 `TLS connect error`。

验证方法：用 `curl` 走代理能正常访问 GitHub，而 `git` 不带代理配置时访问失败。

```bash
curl -x http://127.0.0.1:7890 -o /dev/null -w '%{http_code}\n' https://github.com
```

### 解决方法

为 Git 配置代理后重新拉取。

临时使用（仅本次命令生效）：

```bash
git -c http.proxy=http://127.0.0.1:7890 pull --tags origin master
```

永久配置（只对当前仓库生效）：

```bash
git config http.proxy http://127.0.0.1:7890
git pull --tags origin master
```

如需对本机所有仓库生效，可使用 `--global`：

```bash
git config --global http.proxy http://127.0.0.1:7890
```

撤销当前仓库的代理配置：

```bash
git config --unset http.proxy
```

### 备注

- 代理的 TLS 握手偶尔不稳定，第一次失败时可以多试几次，或检查 FlClash 节点是否正常。
- 排查时可以用 `GIT_CURL_VERBOSE=1 git fetch` 查看 Git 是否走了代理以及卡在哪一步。
