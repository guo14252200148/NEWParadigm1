# Lean 4 核验记录

核验日期：2026-12-19。

## 实际编译环境

- Lean **4.37.1**，core library，Lean 4 Dev 在线编译器（真实 Lean elaborator/kernel）。
- 本地 GitHub 发行包下载受网络限制，故采用在线实际编译；不把未运行的本地 MathLib 文件算作已核验。
- 所有以下命题均为无外部依赖的 Lean 源文件，不使用 `sorry`、`native_decide`、额外公理或不安全证明捷径。
- 大指数文件显式设置 `set_option exponentiation.threshold 50000`，最终六批均显示 `Compiled without errors`，PROBLEMS无诊断。

## 通过批次

| 源文件 | 编译声明数 | 用时 | 内容 |
|---|---:|---:|---|
| `online/RflCore.lean` | 6 | 1.9 s | 两个完整Wieferich同余、模p^3显式余数、364/1755阶同余 |
| `online/OrdersRfl.lean` | 10 | 1.4 s | 364/1755最小阶的全部素因子分支、模p^3余数（含两条与上批重复） |
| `online/CommonExponentRfl.lean` | 7 | 1.5 s | 49140的四种乘积表示、模两个平方及模两素数乘积的平方 |
| `online/StructuresRfl.lean` | 9 | 1.5 s | repdigit/repunit、3·2^13恒等式、3^19跨模关系 |
| `online/CrossRelationsRfl.lean` | 4 | 1.7 s | 底数3及交叉素数费马商的精确幂余数 |
| `online/Primes.lean` | 2 | 1.8 s | Nat.Prime 1093、Nat.Prime 3511（kernel `decide`） |

合计38个已编译声明，其中2个跨文件重复，故36个不同数学命题。

## 最小阶的逻辑使用方式

若 `a^d mod m=1`，且对d的每个不同素因子q都有 `a^(d/q) mod m ≠ 1`，则d就是最小正阶。这里所有非1分支均加强为等于一个显式非1余数，并由Lean验证：

- d=364=2^2·7·13，检查指数182、52、28；
- d=1755=3^3·5·13，检查指数585、351、135。

一般阶提升公式、费马商推导和短恒等式的文字证明在研究报告中给出；本批次形式化的是其具体算术证书，而非整个一般理论库的MathLib重建。

## 诊断与复现

- `logs/online-rfl-threshold-snapshot.txt`
- `logs/online-OrdersRfl-snapshot.txt`
- `logs/online-CommonExponentRfl-snapshot.txt`
- `logs/online-StructuresRfl-snapshot.txt`
- `logs/online-CrossRelationsRfl-snapshot.txt`
- `logs/online-Primes-snapshot.txt`

早期 `decide` 整批超时与指数阈值警告仅作为调试过程记录，不列入最终通过清单。最终文件采用 `rfl` 让Lean核内检查封闭自然数等式，素数性采用 `decide`。
