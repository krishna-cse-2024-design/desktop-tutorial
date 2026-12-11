impl Solution {
    pub fn can_make_subsequence(s: String, t: String) -> bool {
        let s = s.as_bytes();
        let t = t.as_bytes();
        let m = t.len() as isize;
        if s.len() > t.len() {
            return false;
        }

        let mut a: isize = -1;
        let mut b: isize = -1;

        for &ch in s {
            while b + 1 < m && t[(b + 1) as usize] != ch {
                b += 1;
            }
            b = (a + 1).min(b + 1);

            while a + 1 < m && t[(a + 1) as usize] != ch {
                a += 1;
            }
            a += 1;

            if b >= m {
                return false;
            }
        }

        true
    }
}