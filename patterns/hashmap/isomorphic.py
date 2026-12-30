# s=abccbaxyz
# t=xyzzyxabc
#
# s_to_t={a:x,b:y,c:z}
# t_to_s={z:a,y:b,z:c}
#
# if this relation need to be  honored bi directionally.

def isIsomorphic(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    s_to_t = {}   # Tracks forward mapping: s -> t
    t_to_s = {}   # Tracks reverse mapping: t -> s

    for ch_s, ch_t in zip(s, t):
        # 1. Check forward consistency (s -> t)
        if ch_s in s_to_t and s_to_t[ch_s] != ch_t:
            return False

        # 2. Check reverse consistency (t -> s)
        if ch_t in t_to_s and t_to_s[ch_t] != ch_s:
            return False

        # 3. Record the 1-to-1 pair
        s_to_t[ch_s] = ch_t
        t_to_s[ch_t] = ch_s

    return True