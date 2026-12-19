set_option maxHeartbeats 4000000
set_option maxRecDepth 100000

namespace WieferichOnlineStructures

theorem common_exponent_eq_45_mul_1092 : 49140 = 45 * 1092 := by rfl
theorem common_exponent_eq_14_mul_3510 : 49140 = 14 * 3510 := by rfl
theorem common_exponent_eq_135_mul_364 : 49140 = 135 * 364 := by rfl
theorem common_exponent_eq_28_mul_1755 : 49140 = 28 * 1755 := by rfl

theorem p1092_eq_hex_444 : 1092 = 0x444 := by rfl
theorem p3510_eq_octal_6666 : 3510 = 0o6666 := by rfl
theorem d364_eq_octal_554 : 364 = 0o554 := by rfl
theorem d364_eq_444_base9 : 364 = 4 * (9 ^ 2 + 9 + 1) := by decide
theorem d1755_eq_octal_3333 : 1755 = 0o3333 := by rfl
theorem d364_eq_base3_repunit6 : 364 = (3 ^ 6 - 1) / 2 := by decide
theorem p1093_eq_base3_repunit7 : 1093 = (3 ^ 7 - 1) / 2 := by decide
theorem meissner_repunit_link : 3 * 364 = 1093 - 1 := by decide
theorem short_relation_3511 : 3 * 2 ^ 13 = 7 * 3511 - 1 := by decide
theorem cross_power_1093_mod_3511 : 3 ^ 19 % 3511 = 1093 := by decide

end WieferichOnlineStructures
