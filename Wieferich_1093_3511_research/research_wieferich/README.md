# 1093与3511研究复现包

## 入口

- `report.md`：完整研究报告。
- `sources.md`：每个外部事实的来源与证据边界。
- `outline.md`：报告结构。
- `../wieferich_lean/VERIFICATION.md`：Lean实际编译覆盖清单。

## Python复现

环境：Python 3.12、SymPy、python-flint。

```bash
cd research_wieferich
python explore.py > compute.log
python repdigit_scan.py > repdigit_scan.log
python repdigit_scan_extended.py > repdigit_scan_extended.log
python validate_report_values.py
```

最后一条应输出：

```text
All central report values and numerical certificates verified.
```

扩展扫描使用FLINT确定性素性证明和任意精度模幂。其参数域之外不作结论。

## Lean核验

最终有效源码位于 `../wieferich_lean/online/`：

- `RflCore.lean`
- `OrdersRfl.lean`
- `CommonExponentRfl.lean`
- `StructuresRfl.lean`
- `CrossRelationsRfl.lean`
- `Primes.lean`

全部在Lean 4.37.1 core library实际编译通过；无MathLib依赖、无 `sorry`、无 `native_decide`。文本诊断位于 `../wieferich_lean/logs/online-*-snapshot.txt`。

前五组大指数算术使用 `rfl` 和显式 `exponentiation.threshold 50000`；`Primes.lean` 使用kernel `decide`。一般等价定理和短恒等式引理的文字证明在报告中给出，并未声称整个一般理论已完成MathLib形式化。

## 范围声明

- 未发现第三个Wieferich素数，也没有证明其存在或不存在。
- repdigit扫描只覆盖明示稀疏代数族。
- 项目搜索界、启发式、条件性abc结果在报告中分别标注，不混写成无条件定理。
