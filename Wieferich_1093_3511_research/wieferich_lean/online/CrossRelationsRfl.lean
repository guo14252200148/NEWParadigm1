set_option maxRecDepth 100000
set_option exponentiation.threshold 50000

namespace WieferichOnlineCrossRelations

-- q_1093(3) = 312 and q_3511(3) = 7, displayed as exact power residues.
theorem three_pow_1092_mod_1093_sq : 3 ^ 1092 % 1093 ^ 2 = 341017 := by rfl
theorem three_pow_3510_mod_3511_sq : 3 ^ 3510 % 3511 ^ 2 = 24578 := by rfl

-- Cross-prime Fermat quotient residues: -54 mod 1093 and -1 mod 3511.
theorem cross_3511_pow_1092_mod_1093_sq : 3511 ^ 1092 % 1093 ^ 2 = 1135628 := by rfl
theorem cross_1093_pow_3510_mod_3511_sq : 1093 ^ 3510 % 3511 ^ 2 = 12323611 := by rfl

end WieferichOnlineCrossRelations
