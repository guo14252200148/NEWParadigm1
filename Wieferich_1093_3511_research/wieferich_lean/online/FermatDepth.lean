set_option maxHeartbeats 4000000
set_option maxRecDepth 100000

namespace WieferichOnlineDepth

theorem prime_1093 : Nat.Prime 1093 := by decide
theorem prime_3511 : Nat.Prime 3511 := by decide

theorem two_pow_1092_mod_1093_sq : 2 ^ 1092 % 1093 ^ 2 = 1 := by decide
theorem two_pow_1092_mod_1093_cube : 2 ^ 1092 % 1093 ^ 3 = 581794064 := by decide
theorem two_pow_3510_mod_3511_sq : 2 ^ 3510 % 3511 ^ 2 = 1 := by decide
theorem two_pow_3510_mod_3511_cube : 2 ^ 3510 % 3511 ^ 3 = 628683172 := by decide

end WieferichOnlineDepth
