set_option maxHeartbeats 4000000
set_option maxRecDepth 100000

namespace WieferichOnlineOrders

theorem two_pow_364_mod_1093_sq : 2 ^ 364 % 1093 ^ 2 = 1 := by decide
theorem two_pow_182_mod_1093_sq_ne_one : 2 ^ (364 / 2) % 1093 ^ 2 ≠ 1 := by decide
theorem two_pow_52_mod_1093_sq_ne_one : 2 ^ (364 / 7) % 1093 ^ 2 ≠ 1 := by decide
theorem two_pow_28_mod_1093_sq_ne_one : 2 ^ (364 / 13) % 1093 ^ 2 ≠ 1 := by decide
theorem two_pow_364_mod_1093_cube : 2 ^ 364 % 1093 ^ 3 = 1064432260 := by decide

theorem two_pow_1755_mod_3511_sq : 2 ^ 1755 % 3511 ^ 2 = 1 := by decide
theorem two_pow_585_mod_3511_sq_ne_one : 2 ^ (1755 / 3) % 3511 ^ 2 ≠ 1 := by decide
theorem two_pow_351_mod_3511_sq_ne_one : 2 ^ (1755 / 5) % 3511 ^ 2 ≠ 1 := by decide
theorem two_pow_135_mod_3511_sq_ne_one : 2 ^ (1755 / 13) % 3511 ^ 2 ≠ 1 := by decide
theorem two_pow_1755_mod_3511_cube : 2 ^ 1755 % 3511 ^ 3 = 21954602502 := by decide

end WieferichOnlineOrders
