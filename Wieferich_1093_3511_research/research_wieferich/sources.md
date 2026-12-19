# 素材索引与事实追溯

检索日期：2026-12-19。报告中的“计算显示”均由本目录脚本或 Lean 文件产生，不与文献事实混写。

## A. 用户知识库“我的”

### A1《韦费里希质数的调和分形账本》
- media_id: `pdf_cls1_bcf733fc4b6276e30deaa525eb845ff0_0bae18b539390c982fe413bcd58b5358001a6616bb807c13`
- 使用范围：第2–6节的严格算术框架，尤其：
  - 式(4)整数费马商 `Q_p(a)` 与模 p 费马商 `q_p(a)` 的区别；
  - 定理3.1：`H_(p-1)/2 ≡ -2 q_p(2) (mod p)`；
  - 定理5.1：`d=ord_p(2), e=v_p(2^(p-1)-1)` 时，`v_p(2^d-1)=e`、`ord_(p^h)(2)=d p^max(0,h-e)`；
  - 定理6.1及式(22)(23)：Lehmer 高阶桥 `H_m ≡ -2Q+pQ^2 (mod p^2)`；
  - 附录A的精确计算约束。
- 独立核对：1093、3511 的 `e=2`、半行深度1、高位状态及 J 零点由 `explore.py` 重算。
- 编辑问题：式(18)末尾印作 `mod 18`，应由上下文更正为 `mod p`；报告不引用该处为定理依据。
- 不用于证明：信息几何、Fisher度量、自然梯度等后续建模部分。

### A2《透视编码论》及英文版
- 与 Wieferich 条件没有可识别的直接定理连接。其中 prime positions 是编码同步锚点，不应与 Wieferich primes 混同。
- 报告只把“区分定义、假设和计算检验”作为方法参考，不把编码框架搬到数论证明。

## B. 标准论文与书籍

1. E. Lehmer, *On Congruences Involving Bernoulli Numbers and the Quotients of Fermat and Wilson*, Annals of Mathematics 39(2), 1938, 350–360. DOI: 10.2307/1968791。高阶半行费马商同余来源（书目信息亦由A1参考文献核对）。
2. Z.-H. Sun, *Congruences concerning Bernoulli numbers and Bernoulli polynomials*, Discrete Applied Mathematics 105, 2000, 193–223. DOI: 10.1016/S0166-218X(00)00184-0。更高阶推广背景。
3. D. W. Boyd, *A p-adic study of the partial sums of the harmonic series*, Experimental Mathematics 3(4), 1994, 287–302。全指标调和零点的 p-adic 背景。
4. F. G. Dorais, D. Klyve, *A Wieferich Prime Search up to 6.7×10^15*, Journal of Integer Sequences 14 (2011), Article 11.9.2。原文：https://www.cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.pdf 。支持经同行发表记录的可核验搜索界与费马商统计讨论。
5. J. H. Silverman, *Wieferich’s criterion and the abc-conjecture*, Journal of Number Theory 30(2), 1988, 226–237. DOI: 10.1016/0022-314X(88)90019-4。支持：abc猜想蕴含固定底数下 `≫ log X` 个非Wieferich素数；不是无条件结论。
6. H. Graves, M. R. Murty, *The abc conjecture and non-Wieferich primes in arithmetic progressions*, Journal of Number Theory（2013检索文本）。支持算术级数方向的后续条件性结果。
7. J. Dobeš, M. Kureš, *Search for Wieferich Primes through the use of Periodic Binary Strings*, Serdica Journal of Computing 4(3), 2010, 293–300。元数据：https://geodesic.mathdoc.fr/item/SJC_2010_4_3_a0/ 。有限参数范围 `j<=3500,k<=24` 内，周期二进制数加1仅1092、3510给出Wieferich素数。
8. W. Johnson, *On the nonvanishing of Fermat quotients (mod p)*, J. Reine Angew. Math. 292 (1977), 196–200。二进制周期观察的早期来源（由Dobeš–Kureš及OEIS索引）。
9. W. Meissner, 1913原文扫描：https://oeis.org/A001917/a001917.pdf ；N. G. W. H. Beeger, 1922原文入口：https://archive.org/stream/messengerofmathe5051cambuoft#page/148/mode/2up 。历史指数364、1755由OEIS A305184及独立计算交叉核对。
10. K. Conrad, *Wieferich primes*：https://kconrad.math.uconn.edu/blurbs/ugradnumthy/wieferich-primes.pdf 。教学性理论背景；报告中的一般阶提升证明独立写出，不依赖其网页未读段落。

## C. 数据索引（仅作线索，不作唯一权威）

- OEIS A001220：两个已知底数2 Wieferich素数、Dobson关于1092=444_16、3510=6666_8的注释。
- OEIS A305184：`ord_(p^2)(2)=364,1755`；注释还记录364=444_9、1755=3333_8。https://oeis.org/A305184
- MathWorld/OpenProof Network 对 PrimeGrid 2022年12月完成 `2^64` 搜索的二手记录。报告将其明确标为“项目记录/二手汇总，未逐工作单元审计”；可复核同行论文界仍单列Dorais–Klyve的6.7×10^15。
- FactorDB不是本报告Wieferich结论的依据。

## D. 本研究生成的材料

- `explore.py`, `results.json`, `compute.log`：精确阶、深度、p-adic系数、半行高位、进制表示、共同指数、交叉费马商。
- `repdigit_scan.py`, `repdigit_scan_results.json`：小参数域扫描。
- `repdigit_scan_extended.py`, `repdigit_scan_extended_results.json`：253248个候选的扩展扫描；FLINT证明候选素性，精确模幂筛选。
- `../wieferich_lean/online/*.lean`：无 `sorry`、无 `native_decide` 的 Lean 4 核心库证书。
- `../wieferich_lean/logs/online-*-snapshot.txt`：Lean 4.37.1 在线实际编译诊断。

## E. 证据边界

- “只有1093和3511已知”不等于“已证明只有这两个”。
- 有限repdigit筛选不构成通用Wieferich搜索新界。
- 数字表示、交叉商的小值、共同指数可作为结构观察或猜想线索，但单独不构成存在性/无穷性定理。
- Teichmüller、阶提升、费马商加法和短恒等式推导均在报告中独立证明，避免只复述文献。
