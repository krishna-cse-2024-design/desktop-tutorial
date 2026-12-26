class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen = set()
        for b in bulbs:
            if b in seen:
                seen.remove(b)
            else:
                seen.add(b)
        return sorted(seen)
        