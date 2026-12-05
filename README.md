# Cudy TR3600 v1 的 Kwrt 固件代码整理

核对对象是 Kwrt 下载目录里的 TR3600 v1 升级镜像，文件名标为 `12.01.2026`。镜像内部报告 `Kwrt 25.12-SNAPSHOT`，修订号 `11.23.2026`，目标平台为 `mediatek/filogic`。SHA-256 与路由器刷机确认框里的值一致。

- 镜像板号为 `cudy,tr3600-v1`，兼容标识还包含 `R126`。
- 镜像内的软件包数据库列出 340 个包，其中有 LuCI、iStore `0.2.1-r1`、Vantage `1.3.1-r60` 和 Linux 内核 `6.12.118`。
- 根文件系统清单列出 3,227 个普通文件和 355 个符号链接。普通文件中识别出 379 个 ELF 文件。其余文件按开头 4 KiB 内有无 NUL 字节粗分，便于定位可读内容。

[固件下载目录](https://dl.openwrt.ai/firmware/mediatek-filogic/cudy_tr3600-v1/)

## 下载完整整理包

[Kwrt-TR3600-v1-Source.zip](Kwrt-TR3600-v1-Source.zip) 含 170 个文件，保留上游目录以及 Vantage 和 iStore 各自的许可证。完整的 Vantage 和 iStore 逐文件核对结果分别见 [Vantage 清单](vantage-matches.tsv) 和 [iStore 清单](istore-matches.tsv)。

整理包 SHA-256

```text
ec0639f5ea42c346a5a3a305054da352656e89385833ba63e9ef661c677e1326
```

## 文件和源码位置

| 找什么 | 位置 |
| --- | --- |
| 精确文件名、大小、SHA-256 和镜像元数据 | [firmware.json](firmware.json) |
| 镜像实际安装的软件包和版本 | [packages.tsv](packages.tsv) |
| 根文件系统文件路径、类型和哈希 | [rootfs-files.tsv](rootfs-files.tsv) |
| TR3600 板级定义、网络和构建补丁 | [tr3600.patch](tr3600.patch) |
| Kwrt 公开构建流程的快照 | [Openwrt-AutoBuild.yml](Openwrt-AutoBuild.yml) |
| 从原始镜像在本机提取固件内容 | [extract.py](extract.py) |

解包后，可以直接阅读 `rootfs/www/luci-static/` 下的 Web 资源、`rootfs/usr/share/luci/` 下的菜单和页面文件，以及 `rootfs/etc/uci-defaults/`、`rootfs/etc/init.d/` 和 `rootfs/lib/upgrade/` 下的脚本。

## 在电脑上解包

需要 Python 3.11 或以上版本，以及 `squashfs-tools` 提供的 `unsquashfs`。把原始 BIN 放在当前目录，执行下面的命令。输出目录会存放由升级归档拆出的内核、根文件系统镜像，以及展开后的 `rootfs/`。

```sh
python3 extract.py kwrt-12.01.2026-mediatek-filogic-cudy_tr3600-v1-squashfs-sysupgrade.bin extracted
```

脚本会在解包前核对 SHA-256。用普通用户解包时，`/dev/console` 这样的设备节点可能无法创建，普通文件仍可提取。脚本只操作电脑上的文件。

## 逐文件核对的网页和脚本源码

`verified-source/` 收录与固件中安装文件按 SHA-256 完全吻合的上游可读文件。每个组件的 `matches.tsv` 都记录上游路径、固件路径、软件包和哈希。覆盖的是能找到完全一致的文件，其余固件内文件可用解包脚本查看。

- Vantage 共 146 项，来自 [v1.3.1 的提交](https://github.com/anothaDev/luci-theme-vantage/tree/ad03ef833f2b2c9c449d4aee4c108980fd33bed0)。
- iStore 共 12 项，来自 [已核对的上游提交](https://github.com/istoreos/istore/tree/a97ace34f2da358a015b094d326bba2697697f2e)。

## 上游来源

Kwrt 补丁、构建流程和许可文件取自公开的 `25.12` 分支提交 `5128eac18c159d06add7f0d21f61992a70a2e71e`。该提交用于追溯公开资料，尚未核实它与这个 BIN 的逐项构建对应关系。编译后的内核、驱动和 ELF 并不包含完整的原始 C/C++ 工程。分析清单可以帮助按软件包查找源码，当前材料无法复现同一份 BIN。

- [Kwrt 公开分支快照](https://github.com/kiddin9/Kwrt/tree/5128eac18c159d06add7f0d21f61992a70a2e71e)
- [OpenWrt 25.12 上游分支](https://github.com/openwrt/openwrt/tree/openwrt-25.12)
- [LuCI 上游](https://github.com/openwrt/luci)
- [iStore 上游](https://github.com/istoreos/istore)
- [Vantage 上游](https://github.com/anothaDev/luci-theme-vantage)
