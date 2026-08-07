class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        MOD = 1337
        result = 1
        a %= MOD
        
        for digit in b:
            # result = (result^10 * a^digit) mod MOD
            result = (self.powMod(result, 10, MOD) * self.powMod(a, digit, MOD)) % MOD
        
        return result
    
    def powMod(self, base: int, exp: int, mod: int) -> int:
        result = 1
        base %= mod
        while exp > 0:
            if exp & 1:
                result = (result * base) % mod
            base = (base * base) % mod
            exp >>= 1
        return result
